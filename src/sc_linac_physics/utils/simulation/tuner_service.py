import asyncio
from asyncio import sleep
from random import uniform

from caproto import ChannelType
from caproto.server import (
    PVGroup,
    pvproperty,
    PvpropertyDouble,
    PvpropertyInteger,
    PvpropertyBoolEnum,
    PvpropertyEnum,
    PvpropertyFloat,
)

from sc_linac_physics.utils.sc_linac.linac_utils import (
    ESTIMATED_MICROSTEPS_PER_HZ,
    ESTIMATED_MICROSTEPS_PER_HZ_HL,
    MICROSTEPS_PER_STEP,
    PIEZO_HZ_PER_VOLT,
)
from sc_linac_physics.utils.sc_linac.tuner_response import TunerResponse
from sc_linac_physics.utils.simulation.cavity_service import CavityPVGroup
from sc_linac_physics.utils.simulation.severity_prop import SeverityProp


def _to_float(value):
    """Best-effort float from a caproto channel value (may be a sequence)."""
    if isinstance(value, (list, tuple)):
        value = value[0] if value else None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


# PZT:CHA_TESTSTAT / CHB_TESTSTAT states on production (lcls-srv01,
# 2026-10-14).
_CHANNEL_TEST_STATES = ("Pass", "Warning", "Fail")


def _enum_to_int(value, enum_strings):
    """Best-effort conversion for caproto enum values to integer index."""
    if isinstance(value, int):
        return value

    if isinstance(value, bytes):
        value = value.decode(errors="ignore")

    if isinstance(value, str):
        value = value.strip()
        if value.isdigit():
            return int(value)
        if value in enum_strings:
            return enum_strings.index(value)

    return -1


class StepperPVGroup(PVGroup):
    # The command PVs (MOV_REQ_*, ABORT_REQ, TOT*_RESET) are two-state enums
    # with blank labels on lcls-srv01 (2026-10-14). A putter can't tell a 0
    # from a 1, so any put counts as a request.
    move_pos = pvproperty(
        value=0,
        name="MOV_REQ_POS",
        dtype=ChannelType.ENUM,
        enum_strings=("", ""),
    )
    move_neg = pvproperty(
        value=0,
        name="MOV_REQ_NEG",
        dtype=ChannelType.ENUM,
        enum_strings=("", ""),
    )
    abort = pvproperty(
        value=0,
        name="ABORT_REQ",
        dtype=ChannelType.ENUM,
        enum_strings=("", ""),
    )
    step_des: PvpropertyInteger = pvproperty(value=0, name="NSTEPS")
    max_steps = pvproperty(name="NSTEPS.DRVH")
    speed: PvpropertyInteger = pvproperty(value=20000, name="VELO")
    step_tot: PvpropertyInteger = pvproperty(value=0, name="REG_TOTABS")
    step_signed: PvpropertyInteger = pvproperty(value=0, name="REG_TOTSGN")
    reset_tot = pvproperty(
        value=0,
        name="TOTABS_RESET",
        dtype=ChannelType.ENUM,
        enum_strings=("", ""),
    )
    reset_signed = pvproperty(
        value=0,
        name="TOTSGN_RESET",
        dtype=ChannelType.ENUM,
        enum_strings=("", ""),
    )
    steps_cold_landing = pvproperty(name="NSTEPS_COLD")
    nsteps_park = pvproperty(name="NSTEPS_PARK", value=5000000)
    push_signed_cold = pvproperty(name="PUSH_NSTEPS_COLD.PROC")
    push_signed_park = pvproperty(name="PUSH_NSTEPS_PARK.PROC")
    motor_moving: PvpropertyBoolEnum = pvproperty(
        value=0,
        name="STAT_MOV",
        enum_strings=("Not moving", "Moving"),
        dtype=ChannelType.ENUM,
    )
    motor_done: PvpropertyBoolEnum = pvproperty(
        value=1,
        name="STAT_DONE",
        enum_strings=("Not done", "Done"),
        dtype=ChannelType.ENUM,
    )
    hardware_sum = pvproperty(
        value=0.0, name="HWSTATSUM", dtype=ChannelType.DOUBLE
    )
    limit_switch_a = pvproperty(
        value=0,
        name="STAT_LIMA",
        dtype=ChannelType.ENUM,
        enum_strings=("Not at limit", "At limit"),
    )
    limit_switch_b = pvproperty(
        value=0,
        name="STAT_LIMB",
        dtype=ChannelType.ENUM,
        enum_strings=("Not at limit", "At limit"),
    )
    hz_per_microstep = pvproperty(
        value=1 / ESTIMATED_MICROSTEPS_PER_HZ,
        name="SCALE",
        dtype=ChannelType.FLOAT,
    )

    @hz_per_microstep.startup
    async def hz_per_microstep(self, instance, async_lib):
        nominal = (
            1 / ESTIMATED_MICROSTEPS_PER_HZ_HL
            if self.cavity_group.is_hl
            else 1 / ESTIMATED_MICROSTEPS_PER_HZ
        )
        # +/-20% is the production acceptance band, not an arbitrary spread:
        # a cavity is driven to 1.3 GHz only once its measured sensitivity is
        # within 20% of -1.4 Hz/step (Holzbauer et al., "Production Tuner
        # Testing for LCLS-II Cryomodule Production", IPAC'18 WEPML004,
        # https://proceedings.jacow.org/IPAC2018/papers/wepml004.pdf). So a
        # simulated cavity lands anywhere a real accepted one could.
        #
        # This is the simulator setting SCALE's starting value, not a client
        # writing it. verify_value=False skips SCALE's putter, the function
        # caproto runs on a client write, which would revert this one.
        await instance.write(
            uniform(0.8 * nominal, 1.2 * nominal), verify_value=False
        )

    @hz_per_microstep.putter
    async def hz_per_microstep(self, instance, value):
        # SCALE is derived on real IOCs (SCALE = SCALE_CALC.B / 256), so
        # direct client writes are silently reverted. Only hz_per_step_calc's
        # putter (via instance.write(), which bypasses this putter) may
        # update this value.
        return instance.value

    # SCALE is derived on real IOCs: SCALE = SCALE_CALC.B / 256. Model that
    # dependency so SCALE is only updated by writing the (writable) calc field,
    # not by writing SCALE directly.
    hz_per_step_calc = pvproperty(
        value=0.0,
        name="SCALE_CALC.B",
        dtype=ChannelType.FLOAT,
    )

    @hz_per_step_calc.putter
    async def hz_per_step_calc(self, instance, value):
        # Skip the SCALE putter (which reverts direct client writes) — this
        # is the derived-field update path, the only legitimate way to
        # change SCALE.
        await self.hz_per_microstep.write(
            value / MICROSTEPS_PER_STEP, verify_value=False
        )
        return value

    def __init__(self, prefix, cavity_group, piezo_group):
        super().__init__(prefix)
        self.cavity_group: CavityPVGroup = cavity_group
        self.piezo_group: PiezoPVGroup = piezo_group
        self._move_task: asyncio.Task | None = None
        # Set by any put to ABORT_REQ, cleared when move() has stopped.
        self._abort_requested = False
        # Lets only one move start at a time. Starting one checks that the
        # motor isn't moving, writes MOTOR_MOVING, then creates the task.
        # MOVE_POS and MOVE_NEG are separate PVs, and a write to one can run
        # during the MOTOR_MOVING write. Without this lock, moves in opposite
        # directions could both start.
        self._move_start_lock = asyncio.Lock()
        # Nominal microsteps per Hz from linac_utils. Only a fallback:
        # _hz_per_microstep_now uses it when SCALE is missing or zero.
        # Otherwise the simulated cavity responds by its SCALE value.
        if not self.cavity_group.is_hl:
            self.steps_per_hertz = ESTIMATED_MICROSTEPS_PER_HZ
        else:
            self.steps_per_hertz = ESTIMATED_MICROSTEPS_PER_HZ_HL
        # H1/H2 cavities with a packaged response curve move along it, so the
        # sim has the flat zone near -250 kHz that one SCALE can't model.
        self.response: TunerResponse | None = (
            TunerResponse.for_cavity(self.cavity_group.prefix)
            if self.cavity_group.is_hl
            else None
        )

    # Restored: these were dropped while the PVs stayed defined, which made
    # StepperTuner.reset_signed_steps() a silent no-op in simulation. The
    # tuning phase calls it at the head of every probe move, so REG_TOTSGN
    # kept accumulating and both the plotted step axis and the NSTEPS_COLD
    # written after tuning came out wrong against sc-sim.
    @reset_tot.putter
    async def reset_tot(self, instance, value):
        await self.step_tot.write(0)
        return 0

    @reset_signed.putter
    async def reset_signed(self, instance, value):
        await self.step_signed.write(0)
        return 0

    @abort.putter
    async def abort(self, instance, value):
        self._abort_requested = True
        return 0

    def _detune_after(self, microsteps: float) -> float:
        """Real detune after moving microsteps from the current detune.

        Positive microsteps raise the detune; move() applies the direction.
        With a response curve the move follows the curve across bins, so the
        endpoint depends only on the microsteps, not on VELO (how many go in
        each chunk). Without one, the move uses SCALE at the current detune,
        which is the same everywhere.
        """
        detune = self.cavity_group.detune.value
        if self.response is not None:
            return self.response.detune_at(
                self.response.position(detune) + microsteps
            )
        return detune + microsteps * self._hz_per_microstep_now()

    def _hz_per_microstep_now(self) -> float:
        """Hz of detune per microstep at the current detune.

        An H1/H2 cavity with a packaged response curve (TunerResponse) uses
        the curve's local slope at its real detune (DFBEST). Writing SCALE
        then doesn't change how that cavity moves, as on the machine: the
        tuner's response is the tuner's, and SCALE is only the controls'
        estimate of it. Every other cavity uses the SCALE PV, as below.

        SCALE is the single source of truth for how the simulated cavity
        responds to the stepper. Deriving the response from a separate constant
        instead let the two disagree: SCALE is seeded to a random value within
        ±20% of nominal, so a probe measuring the true response could never
        match the SCALE readback, and pushing a freshly measured value to SCALE
        changed nothing about how the simulation behaved.
        """
        if self.response is not None:
            return self.response.hz_per_microstep(
                self.cavity_group.detune.value
            )
        scale = _to_float(self.hz_per_microstep.value)
        if scale is None or scale == 0.0:
            # Fall back to the nominal slope rather than freezing the tuner.
            return 1.0 / self.steps_per_hertz
        return abs(scale)

    async def move(self, move_sign_des: int):
        await self.motor_moving.write("Moving")
        steps = 0
        step_change = move_sign_des * self.speed.value
        freq_move_sign = (
            move_sign_des if self.cavity_group.is_hl else -move_sign_des
        )
        starting_detune = self.cavity_group.detune.value

        while (
            self.step_des.value - steps >= self.speed.value
            and not self._abort_requested
        ):
            await self.step_tot.write(self.step_tot.value + self.speed.value)
            await self.step_signed.write(self.step_signed.value + step_change)

            steps += self.speed.value
            new_detune = self._detune_after(freq_move_sign * self.speed.value)

            await self.cavity_group.write_detune(new_detune)
            await sleep(1)

        if self._abort_requested:
            await self.motor_moving.write("Not moving")
            self._abort_requested = False
            return

        remainder = self.step_des.value - steps
        await self.step_tot.write(self.step_tot.value + remainder)
        step_change = move_sign_des * remainder
        await self.step_signed.write(self.step_signed.value + step_change)

        new_detune = self._detune_after(freq_move_sign * remainder)

        enable_int = _enum_to_int(
            self.piezo_group.enable_stat.value,
            self.piezo_group.enable_stat.enum_strings,
        )
        feedback_int = _enum_to_int(
            self.piezo_group.feedback_mode_stat.value,
            self.piezo_group.feedback_mode_stat.enum_strings,
        )
        if enable_int == 1 and feedback_int == 1:
            freq_change = new_detune - starting_detune
            voltage_change = freq_change * (1 / PIEZO_HZ_PER_VOLT)
            await self.piezo_group.voltage.write(
                self.piezo_group.voltage.value + voltage_change
            )
        await self.cavity_group.write_detune(new_detune)

        await self.motor_moving.write("Not moving")
        await self.motor_done.write("Done")

    async def _start_move(self, move_sign_des: int):
        """Run move() as a task so the put returns at once.

        A move can take NSTEPS / VELO seconds, minutes for a park move.
        Awaiting it in the putter held the client's put that long. MOTOR_MOVING
        is set here, before the task starts, so a client polling right after
        the put sees Moving. A move requested while one is running is ignored,
        so two moves never write step and detune PVs at the same time.
        """
        async with self._move_start_lock:
            if self._move_task is not None and not self._move_task.done():
                self.log.warning(
                    f"{self.prefix} stepper already moving; move ignored"
                )
                return
            await self.motor_moving.write("Moving")
            self._move_task = asyncio.get_running_loop().create_task(
                self.move(move_sign_des)
            )

    @move_neg.putter
    async def move_neg(self, instance, value):
        await self._start_move(-1)
        return 0

    @move_pos.putter
    async def move_pos(self, instance, value):
        await self._start_move(1)
        return 0


class PiezoPVGroup(PVGroup):
    simulate_failure = pvproperty(
        name="SIM_FAIL",
        value=0,
        dtype=ChannelType.ENUM,
        enum_strings=(
            "No Failure",
            "Channel A Fail (Low Cap)",
            "Channel B Fail (Low Cap)",
            "Both Fail (No Connection)",
            "Channel A Fail (High Cap)",
            "Timeout",
        ),
    )
    enable: PvpropertyEnum = pvproperty(
        name="ENABLE",
        value=0,
        dtype=ChannelType.ENUM,
        enum_strings=("Disable", "Enable"),
    )
    enable_stat = pvproperty(
        name="ENABLESTAT",
        dtype=ChannelType.ENUM,
        value=0,
        enum_strings=("Not enabled", "Enabled"),
    )
    feedback_mode = pvproperty(
        value=1,
        name="MODECTRL",
        dtype=ChannelType.ENUM,
        enum_strings=("Manual", "Feedback"),
    )
    feedback_mode_stat = pvproperty(
        name="MODESTAT",
        value=1,
        dtype=ChannelType.ENUM,
        enum_strings=("Manual", "Feedback", "Chirp", "Unknown"),
    )
    dc_setpoint = pvproperty(name="DAC_SP", value=0.0, dtype=ChannelType.FLOAT)
    bias_enable = pvproperty(
        name="BIAS_ENABLE_SET",
        value=0,
        dtype=ChannelType.ENUM,
        enum_strings=("Disable", "Enable"),
    )
    bias_voltage = pvproperty(
        name="BIAS_RBV", value=0.0, dtype=ChannelType.FLOAT, read_only=True
    )

    # Pre-RF Test PVs. Production has no "Not Tested" state, so a fresh or
    # reset channel reads Fail (2) until a test passes it.
    prerf_test_start = pvproperty(
        name="TESTSTRT",
        value=0,
        dtype=ChannelType.ENUM,
        enum_strings=("", ""),
    )
    prerf_cha_status = pvproperty(
        name="CHA_TESTSTAT",
        dtype=ChannelType.ENUM,
        value=2,
        enum_strings=_CHANNEL_TEST_STATES,
    )

    prerf_chb_status = pvproperty(
        name="CHB_TESTSTAT",
        dtype=ChannelType.ENUM,
        value=2,
        enum_strings=_CHANNEL_TEST_STATES,
    )
    prerf_cha_testmsg = pvproperty(
        name="TESTMSG1", value="", dtype=ChannelType.STRING
    )
    prerf_chb_testmsg = pvproperty(
        name="TESTMSG2",
        value="",
        dtype=ChannelType.STRING,
    )
    capacitance_a: PvpropertyFloat = pvproperty(
        name="CHA_C", value=0.0, dtype=ChannelType.FLOAT
    )
    capacitance_b: PvpropertyFloat = pvproperty(
        name="CHB_C", value=0.0, dtype=ChannelType.FLOAT
    )
    prerf_test_status: PvpropertyEnum = pvproperty(
        name="TESTSTS",
        dtype=ChannelType.ENUM,
        value=1,
        enum_strings=("Crash", "Complete", "Running"),
    )

    # With-RF Test PVs
    withrf_run_check = pvproperty(
        name="RFTESTSTRT",
        value=0,
        dtype=ChannelType.ENUM,
        enum_strings=("", ""),
    )
    # Production's index 0 is Crash, so a fresh sim idles at Complete.
    withrf_check_status: PvpropertyEnum = pvproperty(
        name="RFTESTSTS",
        dtype=ChannelType.ENUM,
        value=1,
        enum_strings=("Crash", "Complete", "Running"),
    )
    withrf_status = pvproperty(
        name="RFTESTSTAT",
        dtype=ChannelType.ENUM,
        value=0,
        enum_strings=("Pass", "Warning", "Fail"),
    )
    amplifiergain_a = pvproperty(
        name="CHA_AMPGAIN", value=0.0, dtype=ChannelType.FLOAT
    )
    amplifiergain_b = pvproperty(
        name="CHB_AMPGAIN", value=0.0, dtype=ChannelType.FLOAT
    )
    withrf_push_dfgain = pvproperty(name="PUSH_DFGAIN.PROC", value=0)
    withrf_save_dfgain = pvproperty(name="SAVE_DFGAIN.PROC", value=0)
    detunegain_new = pvproperty(
        name="DFGAIN_NEW", value=0.0, dtype=ChannelType.FLOAT
    )

    # Status PVs
    hardware_sum = pvproperty(
        value=0.0, name="HWSTATSUM", dtype=ChannelType.DOUBLE
    )
    feedback_sum = pvproperty(
        value=0.0, name="FBSTATSUM", dtype=ChannelType.DOUBLE
    )

    integrator_sp: PvpropertyFloat = pvproperty(
        name="INTEG_SP", value=0, dtype=ChannelType.FLOAT
    )
    integrator_lim_status = SeverityProp(name="INTEG_AT_LIM", value=0)

    voltage: PvpropertyDouble = pvproperty(
        name="V", value=17.0, dtype=ChannelType.DOUBLE
    )
    scale: PvpropertyDouble = pvproperty(
        name="SCALE", value=20.0, dtype=ChannelType.DOUBLE
    )

    def __init__(self, prefix, cavity_group):
        super().__init__(prefix)
        self.cavity_group: CavityPVGroup = cavity_group

    @enable.putter
    async def enable(self, instance, value):
        """Update enable status when enable command is issued."""
        if isinstance(value, str):
            is_enabled = value in ("Enable", "Enabled")
        else:
            is_enabled = int(value) == 1

        await self.enable_stat.write(1 if is_enabled else 0)
        if not is_enabled:  # Disabled
            # Dropping to Manual on disable has to move the *commanded* mode as
            # well as the status. Writing MODESTAT alone leaves MODECTRL saying
            # "Feedback" with no way to reconcile. Piezo.disable_feedback()
            # writes MODECTRL only until MODESTAT reads Manual. Once it does,
            # MODECTRL is never written again, and the pair stays split for the
            # rest of the session. Real IOCs keep status following control; the
            # simulator has to model that or every commissioning screen that
            # shows both PVs reports a mismatch that hardware would never have.
            await self.feedback_mode_stat.write(0)
            await self.feedback_mode.write(0, verify_value=False)
        return value

    @bias_enable.putter
    async def bias_enable(self, instance, value):
        """Drive BIAS_RBV to the fixed bias voltage or 0 V."""
        if isinstance(value, str):
            is_enabled = value == "Enable"
        else:
            is_enabled = int(value) == 1
        # 25 V is the fixed LCLS-II linac bias from the IOC change notice.
        await self.bias_voltage.write(25.0 if is_enabled else 0.0)
        return value

    @prerf_test_start.putter
    async def prerf_test_start(self, instance, value):
        """Simulate pre-RF test execution. TESTSTRT reads back 0."""
        print("Starting Pre-RF test simulation...")

        # Set test status to Running (index 2)
        await self.prerf_test_status.write(2)  # Running

        # Reset previous test results to Fail (index 2)
        await self.prerf_cha_status.write(2)  # Fail until the test passes
        await self.prerf_chb_status.write(2)
        await self.capacitance_a.write(0.0)
        await self.capacitance_b.write(0.0)
        await self.prerf_cha_testmsg.write("Testing...")
        await self.prerf_chb_testmsg.write("Testing...")

        await sleep(1)

        # caproto enum values can be ints, bytes, or enum strings.
        fail_mode = _enum_to_int(
            self.simulate_failure.value,
            self.simulate_failure.enum_strings,
        )

        if fail_mode == 0:  # No failure
            await self.prerf_cha_status.write(0)  # Pass
            await self.prerf_chb_status.write(0)  # Pass
            await self.capacitance_a.write(25.3)
            await self.capacitance_b.write(24.8)
            await self.prerf_cha_testmsg.write("Test passed")
            await self.prerf_chb_testmsg.write("Test passed")

        elif fail_mode == 1:  # Channel A fails
            await self.prerf_cha_status.write(2)  # Fail
            await self.prerf_chb_status.write(0)  # Pass
            await self.capacitance_a.write(10.5)
            await self.capacitance_b.write(24.8)
            await self.prerf_cha_testmsg.write("Low capacitance detected")
            await self.prerf_chb_testmsg.write("Test passed")

        elif fail_mode == 2:  # Channel B fails
            await self.prerf_cha_status.write(0)
            await self.prerf_chb_status.write(2)
            await self.capacitance_a.write(25.3)
            await self.capacitance_b.write(5.2)
            await self.prerf_cha_testmsg.write("Test passed")
            await self.prerf_chb_testmsg.write("Low capacitance detected")

        elif fail_mode == 3:  # Both channels fail
            await self.prerf_cha_status.write(2)
            await self.prerf_chb_status.write(2)
            await self.capacitance_a.write(0.1)
            await self.capacitance_b.write(0.2)
            await self.prerf_cha_testmsg.write("No connection detected")
            await self.prerf_chb_testmsg.write("No connection detected")

        elif fail_mode == 4:  # High capacitance
            await self.prerf_cha_status.write(2)
            await self.prerf_chb_status.write(0)
            await self.capacitance_a.write(45.7)
            await self.capacitance_b.write(24.8)
            await self.prerf_cha_testmsg.write("High capacitance detected")
            await self.prerf_chb_testmsg.write("Test passed")

        elif fail_mode == 5:  # Timeout
            await self.prerf_cha_status.write(2)
            await self.prerf_chb_status.write(2)
            await self.capacitance_a.write(0.0)
            await self.capacitance_b.write(0.0)
            await self.prerf_cha_testmsg.write("Test timeout")
            await self.prerf_chb_testmsg.write("Test timeout")

        else:  # Unknown
            await self.prerf_cha_status.write(2)
            await self.prerf_chb_status.write(2)
            await self.prerf_cha_testmsg.write("Unknown failure mode")
            await self.prerf_chb_testmsg.write("Unknown failure mode")

        # Set test status to Complete
        await self.prerf_test_status.write(1)  # Complete

        # Evaluate pass/fail using enum index (0 == Pass), not display text.
        overall_pass = (
            _enum_to_int(
                self.prerf_cha_status.value,
                self.prerf_cha_status.enum_strings,
            )
            == 0
            and _enum_to_int(
                self.prerf_chb_status.value,
                self.prerf_chb_status.enum_strings,
            )
            == 0
        )

        if overall_pass:
            print("Pre-RF test complete: PASS")
        else:
            print("Pre-RF test complete: FAIL")

        return 0

    @feedback_mode.putter
    async def feedback_mode(self, instance, value):
        """Update feedback mode status."""
        # Must go through _enum_to_int: caproto reports this enum as the int 0
        # only while untouched, and as the string "Disabled" once it has been
        # written. A bare `== 0` therefore passes on a fresh IOC and silently
        # stops matching afterwards, letting a disabled piezo accept mode
        # commands it should refuse.
        enable_int = _enum_to_int(
            self.enable_stat.value, self.enable_stat.enum_strings
        )
        if enable_int == 0:
            print("Warning: Cannot change feedback mode while disabled")
            return instance.value  # Don't change if disabled
        await self.feedback_mode_stat.write(value)
        return value

    @withrf_run_check.putter
    async def withrf_run_check(self, instance, value):
        """Simulate with-RF test execution. RFTESTSTRT reads back 0."""
        print("Starting With-RF test simulation...")
        await self.withrf_check_status.write(2)  # Running

        await sleep(3)

        # Simulate successful with-RF test
        await self.withrf_status.write(0)  # Pass
        await self.amplifiergain_a.write(1.05)
        await self.amplifiergain_b.write(0.98)
        # Arbitrary sim value, so the phase has a detune gain to review.
        await self.detunegain_new.write(0.85)

        await self.withrf_check_status.write(1)  # Complete
        print("With-RF test complete: PASS")
        return 0

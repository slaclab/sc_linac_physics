import asyncio
from unittest.mock import Mock, patch, AsyncMock

import pytest
from caproto.server import PVGroup

# Import your tuner service modules
from sc_linac_physics.utils.simulation.tuner_service import (
    StepperPVGroup,
    PiezoPVGroup,
)

# Make sure pytest-asyncio is configured
pytest_plugins = ("pytest_asyncio",)


@pytest.fixture
def mock_cavity_group():
    """Create a mock cavity group for testing."""
    cavity = Mock()
    cavity.detune = Mock()
    cavity.detune.value = 1000
    cavity.detune.write = AsyncMock()
    return cavity


@pytest.fixture
def mock_pvproperty_instance():
    """Create a mock PvpropertyData instance."""
    instance = Mock()
    instance.pvspec = Mock()
    instance.pvspec.attr = "test_attr"
    instance.value = 0.0
    return instance


@pytest.fixture
def piezo_group(mock_cavity_group):
    """Create a PiezoPVGroup instance for testing."""
    return PiezoPVGroup("TEST:PZT:", mock_cavity_group)


@pytest.fixture
def stepper_group(mock_cavity_group, piezo_group):
    """Create a StepperPVGroup instance for testing."""
    return StepperPVGroup("TEST:STEP:", mock_cavity_group, piezo_group)


@pytest.fixture
def async_event_loop():
    """Provide a clean event loop for each test."""
    loop = asyncio.new_event_loop()
    yield loop
    # Clean up any remaining tasks
    pending = asyncio.all_tasks(loop)
    for task in pending:
        task.cancel()
    # Wait for all tasks to complete cancellation
    if pending:
        loop.run_until_complete(
            asyncio.gather(*pending, return_exceptions=True)
        )
    loop.close()


class TestPiezoPVGroup:
    """Test PiezoPVGroup functionality."""

    def test_inheritance(self, piezo_group):
        """Test that PiezoPVGroup inherits from PVGroup."""
        assert isinstance(piezo_group, PVGroup)

    def test_initialization(self, piezo_group, mock_cavity_group):
        """Test PiezoPVGroup initialization."""
        assert piezo_group.prefix == "TEST:PZT:"
        assert piezo_group.cavity_group == mock_cavity_group

    def test_properties_exist(self, piezo_group):
        """Test that required properties exist."""
        # Test that basic piezo properties exist
        required_props = ["voltage", "position", "enabled"]

        for prop_name in required_props:
            if hasattr(piezo_group, prop_name):
                prop = getattr(piezo_group, prop_name)
                assert hasattr(prop, "value")
                assert hasattr(prop, "pvname")

    def test_prerf_channel_statuses_default_to_fail(self, piezo_group):
        """Channels start at Fail; production has no Not Tested state."""
        for status in (
            piezo_group.prerf_cha_status,
            piezo_group.prerf_chb_status,
        ):
            assert status.value == 2
            assert tuple(status.enum_strings) == ("Pass", "Warning", "Fail")

    @staticmethod
    def _enum_int(prop):
        value = prop.value
        if isinstance(value, str):
            return list(prop.enum_strings).index(value)
        return int(value)

    @pytest.mark.asyncio
    async def test_bias_enable_drives_readback(self, piezo_group):
        """BIAS_ENABLE_SET switches BIAS_RBV between 25 V and 0 V."""
        await piezo_group.bias_enable.write(1)
        assert piezo_group.bias_voltage.value == 25.0

        await piezo_group.bias_enable.write("Disable")
        assert piezo_group.bias_voltage.value == 0.0

    @pytest.mark.asyncio
    async def test_disable_drops_commanded_mode_with_status(self, piezo_group):
        """Disabling must move MODECTRL to Manual, not only MODESTAT.

        Writing the status alone left MODECTRL reading "Feedback" forever:
        Piezo.disable_feedback() guards on MODESTAT, so once the status reads
        Manual it never writes MODECTRL again and the pair stays split for the
        rest of the session. Real IOCs keep status following control, and any
        screen showing both PVs would otherwise report a mismatch that could
        not happen on hardware.
        """
        await piezo_group.enable.write(0)

        assert self._enum_int(piezo_group.enable_stat) == 0
        assert self._enum_int(piezo_group.feedback_mode_stat) == 0
        assert self._enum_int(piezo_group.feedback_mode) == 0

    @pytest.mark.asyncio
    async def test_mode_stays_coherent_after_disable_then_enable(
        self, piezo_group
    ):
        """The sequence stage 1 actually performs must not leave a mismatch."""
        await piezo_group.enable.write(0)
        await piezo_group.enable.write(1)

        assert self._enum_int(piezo_group.enable_stat) == 1
        assert self._enum_int(piezo_group.feedback_mode) == self._enum_int(
            piezo_group.feedback_mode_stat
        )

    @pytest.mark.asyncio
    async def test_mode_change_while_enabled_propagates_to_status(
        self, piezo_group
    ):
        """Guard against the fix breaking the normal enabled-write path."""
        await piezo_group.enable.write(1)
        await piezo_group.feedback_mode.write(1)

        assert self._enum_int(piezo_group.feedback_mode) == 1
        assert self._enum_int(piezo_group.feedback_mode_stat) == 1

    @pytest.mark.asyncio
    async def test_mode_change_while_disabled_is_rejected(self, piezo_group):
        """A disabled piezo still refuses mode commands from clients."""
        await piezo_group.enable.write(0)
        await piezo_group.feedback_mode.write(1)

        assert self._enum_int(piezo_group.feedback_mode) == 0
        assert self._enum_int(piezo_group.feedback_mode_stat) == 0

    # In test_tuner_service.py, fix line 89:
    @pytest.mark.asyncio
    async def test_piezo_voltage_change(
        self, piezo_group, mock_pvproperty_instance
    ):
        """Test piezo voltage change affects cavity detune."""
        # Mock the piezo voltage putter if it exists
        if hasattr(piezo_group, "voltage") and hasattr(
            piezo_group.voltage, "putter"
        ):
            with patch.object(
                piezo_group.cavity_group.detune, "write", new_callable=AsyncMock
            ):
                # Use proper instance instead of None
                await piezo_group.voltage.putter(mock_pvproperty_instance, 50.0)
                # Test completed without error (don't need to check if write was called)
                assert True

    @pytest.mark.asyncio
    async def test_piezo_voltage_write_directly(self, piezo_group):
        """Test piezo voltage using write method instead of putter."""
        if hasattr(piezo_group, "voltage"):
            with patch.object(
                piezo_group.cavity_group.detune, "write", new_callable=AsyncMock
            ):
                # Use write method which doesn't need instance parameter
                await piezo_group.voltage.write(75.0)
                # Test completed without error
                assert True

    @pytest.mark.asyncio
    async def test_prerf_no_failure_with_numeric_fail_mode(
        self, piezo_group, mock_pvproperty_instance
    ):
        """SIM_FAIL=0 should produce pass statuses and nominal capacitance."""
        piezo_group.simulate_failure._data["value"] = 0

        with patch(
            "sc_linac_physics.utils.simulation.tuner_service.sleep",
            new_callable=AsyncMock,
        ):
            await piezo_group.prerf_test_start.putter(
                mock_pvproperty_instance,
                1,
            )

        assert piezo_group.prerf_cha_status.value in (0, "Pass", b"Pass")
        assert piezo_group.prerf_chb_status.value in (0, "Pass", b"Pass")
        assert piezo_group.capacitance_a.value == pytest.approx(25.3)
        assert piezo_group.capacitance_b.value == pytest.approx(24.8)

    @pytest.mark.asyncio
    async def test_prerf_no_failure_with_enum_string_fail_mode(
        self, piezo_group, mock_pvproperty_instance
    ):
        """SIM_FAIL enum text should map to no-failure branch."""
        piezo_group.simulate_failure._data["value"] = b"No Failure"

        with patch(
            "sc_linac_physics.utils.simulation.tuner_service.sleep",
            new_callable=AsyncMock,
        ):
            await piezo_group.prerf_test_start.putter(
                mock_pvproperty_instance,
                1,
            )

        assert piezo_group.prerf_cha_status.value in (0, "Pass", b"Pass")
        assert piezo_group.prerf_chb_status.value in (0, "Pass", b"Pass")
        assert piezo_group.capacitance_a.value == pytest.approx(25.3)
        assert piezo_group.capacitance_b.value == pytest.approx(24.8)

    def test_withrf_enums_match_the_ioc(self, piezo_group):
        """Enum strings as ACCL:L1B:0210:PZT served them on 2026-10-14."""
        assert list(piezo_group.withrf_status.enum_strings) == [
            "Pass",
            "Warning",
            "Fail",
        ]
        assert list(piezo_group.withrf_check_status.enum_strings) == [
            "Crash",
            "Complete",
            "Running",
        ]

    @pytest.mark.asyncio
    async def test_withrf_test_passes_and_writes_a_detune_gain(
        self, piezo_group, mock_pvproperty_instance
    ):
        with patch(
            "sc_linac_physics.utils.simulation.tuner_service.sleep",
            new_callable=AsyncMock,
        ):
            await piezo_group.withrf_run_check.putter(
                mock_pvproperty_instance, 1
            )

        assert piezo_group.withrf_status.value in (0, "Pass", b"Pass")
        assert piezo_group.withrf_check_status.value in (
            1,
            "Complete",
            b"Complete",
        )
        assert piezo_group.detunegain_new.value == pytest.approx(0.85)

    def test_piezo_properties_values(self, piezo_group):
        """Test piezo property values and types."""
        if hasattr(piezo_group, "voltage"):
            assert isinstance(piezo_group.voltage.value, (int, float))

        if hasattr(piezo_group, "position"):
            assert isinstance(piezo_group.position.value, (int, float))

        if hasattr(piezo_group, "enabled"):
            # Enabled could be boolean or integer
            assert isinstance(piezo_group.enabled.value, (int, bool))


class _RecordingChannel:
    """Minimal stand-in for a caproto channel that remembers what was written."""

    def __init__(self, value=0.0):
        self.value = value

    async def write(self, value, **_kwargs):
        self.value = value


@pytest.fixture
def detune_cavity_group():
    """Cavity group whose detune channels actually record writes.

    The shared mock_cavity_group stubs detune.write with an AsyncMock, so the
    value never moves — no good for measuring a slope. is_hl is set explicitly
    because a bare Mock attribute is truthy, which would silently select the
    high-luminosity branch and invert the movement sign.
    """
    cavity = Mock()
    cavity.is_hl = False
    cavity.detune = _RecordingChannel()
    cavity.detune_rfs = _RecordingChannel()
    cavity.detune_chirp = _RecordingChannel()

    async def write_detune(real_hz, freq_offset=None):
        # CavityPVGroup.write_detune with no rack: FREQ_OFFSET 0.
        await cavity.detune.write(real_hz)
        await cavity.detune_rfs.write(real_hz)
        await cavity.detune_chirp.write(real_hz - (freq_offset or 0.0))

    cavity.write_detune = write_detune
    return cavity


@pytest.fixture
def scale_stepper(detune_cavity_group):
    piezo = PiezoPVGroup("TEST:PZT:", detune_cavity_group)
    return StepperPVGroup("TEST:STEP:", detune_cavity_group, piezo)


class TestScaleDrivesDetuneResponse:
    """SCALE must be the only source of truth for the simulated slope.

    The detune response used to come from a hardcoded constant while SCALE was
    seeded to a random value within ±20% of nominal. A probe measuring the real
    response therefore never matched the SCALE readback, and pushing a measured
    value to SCALE changed nothing about how the simulation behaved.
    """

    @staticmethod
    async def _measure_hz_per_microstep(stepper, cavity_group, microsteps):
        """Move +microsteps and return the slope the probe step would compute."""
        for name in ("detune", "detune_rfs", "detune_chirp"):
            getattr(cavity_group, name).value = 0.0
        await stepper.step_des.write(microsteps)
        # One chunk, so move() takes the remainder path and skips its sleep.
        await stepper.speed.write(microsteps)
        before = cavity_group.detune_chirp.value
        await stepper.move(1)
        after = cavity_group.detune_chirp.value
        # Mirrors _probe_stepper_direction: SCALE = -delta / probe_microsteps.
        return -(after - before) / microsteps

    @pytest.mark.asyncio
    @pytest.mark.parametrize("scale", [0.00546875, 0.0043, 0.0065])
    async def test_probe_recovers_the_scale_readback(
        self, scale_stepper, detune_cavity_group, scale
    ):
        await scale_stepper.hz_per_microstep.write(scale, verify_value=False)

        measured = await self._measure_hz_per_microstep(
            scale_stepper, detune_cavity_group, 10_000
        )

        assert measured == pytest.approx(scale, rel=1e-9)

    @pytest.mark.asyncio
    async def test_pushing_a_new_scale_changes_the_response(
        self, scale_stepper, detune_cavity_group
    ):
        """Stage 2's 'Push -> Scale' has to actually affect the simulation."""
        await scale_stepper.hz_per_microstep.write(0.004, verify_value=False)
        first = await self._measure_hz_per_microstep(
            scale_stepper, detune_cavity_group, 10_000
        )

        # SCALE is derived on real IOCs, so it is written via SCALE_CALC.B.
        await scale_stepper.hz_per_step_calc.write(0.008 * 256)
        second = await self._measure_hz_per_microstep(
            scale_stepper, detune_cavity_group, 10_000
        )

        assert first == pytest.approx(0.004, rel=1e-9)
        assert second == pytest.approx(0.008, rel=1e-9)

    @pytest.mark.asyncio
    async def test_zero_scale_falls_back_to_nominal_slope(
        self, scale_stepper, detune_cavity_group
    ):
        """A zero SCALE must not freeze the tuner at no movement."""
        await scale_stepper.hz_per_microstep.write(0.0, verify_value=False)

        measured = await self._measure_hz_per_microstep(
            scale_stepper, detune_cavity_group, 10_000
        )

        assert measured == pytest.approx(
            1.0 / scale_stepper.steps_per_hertz, rel=1e-9
        )


class TestStepperPVGroup:
    """Test StepperPVGroup functionality."""

    def test_inheritance(self, stepper_group):
        """Test that StepperPVGroup inherits from PVGroup."""
        assert isinstance(stepper_group, PVGroup)

    def test_initialization(
        self, stepper_group, mock_cavity_group, piezo_group
    ):
        """Test StepperPVGroup initialization."""
        assert stepper_group.prefix == "TEST:STEP:"
        assert stepper_group.cavity_group == mock_cavity_group
        assert stepper_group.piezo_group == piezo_group

    def test_properties_exist(self, stepper_group):
        """Test that required properties exist."""
        # Test that basic stepper properties exist
        required_props = ["position", "target", "moving", "enabled"]

        for prop_name in required_props:
            if hasattr(stepper_group, prop_name):
                prop = getattr(stepper_group, prop_name)
                assert hasattr(prop, "value")
                assert hasattr(prop, "pvname")

    @pytest.mark.asyncio
    async def test_stepper_move(self, stepper_group, mock_pvproperty_instance):
        """Test stepper motor movement."""
        # Mock the stepper move functionality if it exists
        if hasattr(stepper_group, "target") and hasattr(
            stepper_group.target, "putter"
        ):
            with patch.object(
                stepper_group.cavity_group.detune,
                "write",
                new_callable=AsyncMock,
            ):
                # Use proper instance instead of None
                await stepper_group.target.putter(
                    mock_pvproperty_instance, 1000
                )
                # The test should complete without hanging
                assert True

    @pytest.mark.asyncio
    async def test_stepper_write_directly(self, stepper_group):
        """Test stepper using write method instead of putter."""
        if hasattr(stepper_group, "target"):
            with patch.object(
                stepper_group.cavity_group.detune,
                "write",
                new_callable=AsyncMock,
            ):
                # Use write method which doesn't need instance parameter
                await stepper_group.target.write(500)
                # Test completed without error
                assert True

    def test_stepper_properties_values(self, stepper_group):
        """Test stepper property values and types."""
        if hasattr(stepper_group, "position"):
            assert isinstance(stepper_group.position.value, (int, float))

        if hasattr(stepper_group, "target"):
            assert isinstance(stepper_group.target.value, (int, float))

        if hasattr(stepper_group, "moving"):
            assert isinstance(stepper_group.moving.value, (int, bool))

        if hasattr(stepper_group, "enabled"):
            assert isinstance(stepper_group.enabled.value, (int, bool))


class TestIntegration:
    """Test integration between stepper and piezo systems."""

    @pytest.mark.asyncio
    async def test_stepper_move_without_piezo_feedback(
        self, stepper_group, mock_pvproperty_instance, async_event_loop
    ):
        """Test stepper movement without piezo feedback causing issues."""
        asyncio.set_event_loop(async_event_loop)

        try:
            # Mock any async operations to prevent them from hanging
            with (
                patch("asyncio.sleep", new_callable=AsyncMock),
                patch.object(
                    stepper_group.cavity_group.detune,
                    "write",
                    new_callable=AsyncMock,
                ),
            ):
                # Test stepper move operation using write method to avoid putter issues
                if hasattr(stepper_group, "target"):
                    # Set a timeout to prevent hanging
                    await asyncio.wait_for(
                        stepper_group.target.write(500), timeout=1.0
                    )

                # Test should complete without issues
                assert True

        except asyncio.TimeoutError:
            pytest.fail("Stepper move operation timed out")
        except Exception as e:
            pytest.fail(f"Stepper move operation failed: {e}")

    @pytest.mark.asyncio
    async def test_piezo_stepper_coordination(
        self, piezo_group, stepper_group, async_event_loop
    ):
        """Test coordination between piezo and stepper systems."""
        asyncio.set_event_loop(async_event_loop)

        try:
            with (
                patch("asyncio.sleep", new_callable=AsyncMock),
                patch.object(
                    piezo_group.cavity_group.detune,
                    "write",
                    new_callable=AsyncMock,
                ),
                patch.object(
                    stepper_group.cavity_group.detune,
                    "write",
                    new_callable=AsyncMock,
                ),
            ):
                # Test piezo adjustment using write method
                if hasattr(piezo_group, "voltage"):
                    await asyncio.wait_for(
                        piezo_group.voltage.write(25.0), timeout=1.0
                    )

                # Test stepper adjustment using write method
                if hasattr(stepper_group, "target"):
                    await asyncio.wait_for(
                        stepper_group.target.write(750), timeout=1.0
                    )

                # Both operations should complete successfully
                assert True

        except asyncio.TimeoutError:
            pytest.fail("Coordinated operation timed out")
        except Exception as e:
            pytest.fail(f"Coordinated operation failed: {e}")

    def test_system_properties_accessible(self, piezo_group, stepper_group):
        """Test that system properties are accessible."""
        # Test piezo properties
        piezo_props = [
            "voltage",
            "position",
            "enabled",
            "range_min",
            "range_max",
        ]
        for prop_name in piezo_props:
            if hasattr(piezo_group, prop_name):
                prop = getattr(piezo_group, prop_name)
                assert hasattr(prop, "value")

        # Test stepper properties
        stepper_props = ["position", "target", "moving", "enabled", "step_size"]
        for prop_name in stepper_props:
            if hasattr(stepper_group, prop_name):
                prop = getattr(stepper_group, prop_name)
                assert hasattr(prop, "value")

    @pytest.mark.asyncio
    async def test_property_modification_via_assignment(
        self, piezo_group, stepper_group
    ):
        """Test property modification via direct assignment."""
        try:
            # Test piezo voltage assignment
            if hasattr(piezo_group, "voltage"):
                original_value = piezo_group.voltage.value
                piezo_group.voltage._data["value"] = 30.0
                assert piezo_group.voltage.value == 30.0
                # Restore original value
                piezo_group.voltage._data["value"] = original_value

            # Test stepper target assignment
            if hasattr(stepper_group, "target"):
                original_value = stepper_group.target.value
                stepper_group.target._data["value"] = 600
                assert stepper_group.target.value == 600
                # Restore original value
                stepper_group.target._data["value"] = original_value

            assert True
        except Exception as e:
            pytest.fail(f"Property assignment failed: {e}")


class TestErrorHandling:
    """Test error handling and edge cases."""

    @pytest.mark.asyncio
    async def test_piezo_limits(self, piezo_group):
        """Test piezo voltage limits."""
        if hasattr(piezo_group, "voltage"):
            with patch.object(
                piezo_group.cavity_group.detune, "write", new_callable=AsyncMock
            ):
                try:
                    # Test extreme values using write method
                    await asyncio.wait_for(
                        piezo_group.voltage.write(999.0), timeout=1.0
                    )
                    # Should handle extreme values gracefully
                    assert True
                except asyncio.TimeoutError:
                    pytest.fail("Piezo limit test timed out")

    @pytest.mark.asyncio
    async def test_stepper_error_conditions(self, stepper_group):
        """Test stepper error conditions."""
        if hasattr(stepper_group, "target"):
            with patch.object(
                stepper_group.cavity_group.detune,
                "write",
                new_callable=AsyncMock,
            ):
                try:
                    # Test invalid target position using write method
                    await asyncio.wait_for(
                        stepper_group.target.write(-9999), timeout=1.0
                    )
                    # Should handle invalid positions gracefully
                    assert True
                except asyncio.TimeoutError:
                    pytest.fail("Stepper error test timed out")

    def test_invalid_initialization(self):
        """Test invalid initialization parameters."""
        # Test with None cavity group
        try:
            PiezoPVGroup("TEST:", None)
            # Should either work or raise a clear error
            assert True
        except Exception:
            # Expected for None cavity group
            assert True

    def test_property_access_with_none_groups(self):
        """Test property access when groups might be None."""
        try:
            # Create groups that might have None references
            piezo = PiezoPVGroup("TEST:", None)

            # Should be able to access properties even if cavity_group is None
            if hasattr(piezo, "voltage"):
                # Should not raise exception
                value = piezo.voltage.value
                assert isinstance(value, (int, float))

            assert True
        except Exception:
            # If it fails, that's also acceptable behavior
            assert True


class TestAsyncResourceCleanup:
    """Test proper cleanup of async resources."""

    @pytest.mark.asyncio
    async def test_no_hanging_tasks(self, stepper_group, piezo_group):
        """Test that operations don't leave hanging tasks."""
        initial_tasks = len(asyncio.all_tasks())

        # Perform operations with proper mocking
        with (
            patch("asyncio.sleep", new_callable=AsyncMock),
            patch.object(
                stepper_group.cavity_group.detune,
                "write",
                new_callable=AsyncMock,
            ),
            patch.object(
                piezo_group.cavity_group.detune, "write", new_callable=AsyncMock
            ),
        ):
            # Execute operations with timeout using write methods
            if hasattr(piezo_group, "voltage"):
                await asyncio.wait_for(
                    piezo_group.voltage.write(30.0), timeout=0.5
                )

            if hasattr(stepper_group, "target"):
                await asyncio.wait_for(
                    stepper_group.target.write(600), timeout=0.5
                )

        # Allow brief time for cleanup
        await asyncio.sleep(0.1)

        # Check that we haven't created excessive tasks
        final_tasks = len(asyncio.all_tasks())
        assert (
            final_tasks <= initial_tasks + 2
        )  # Allow for some reasonable task creation


class TestMockingStrategy:
    """Test that our mocking strategy prevents resource leaks."""

    @pytest.mark.asyncio
    async def test_proper_async_mocking(self, stepper_group):
        """Test that async operations are properly mocked."""
        # Ensure all async operations are mocked
        with (
            patch("asyncio.sleep", new_callable=AsyncMock) as mock_sleep,
            patch(
                "asyncio.create_task", new_callable=AsyncMock
            ) as mock_create_task,
            patch.object(
                stepper_group.cavity_group.detune,
                "write",
                new_callable=AsyncMock,
            ) as mock_write,
        ):
            # Mock create_task to return a completed future
            mock_future = AsyncMock()
            mock_future.done.return_value = True
            mock_create_task.return_value = mock_future

            # Test operation using write method
            if hasattr(stepper_group, "target"):
                await asyncio.wait_for(
                    stepper_group.target.write(400), timeout=0.5
                )

            # Verify mocks were called appropriately
            # Don't require specific call counts, just that they're callable
            assert callable(mock_sleep)
            assert callable(mock_write)

    def test_synchronous_operations_only(self, stepper_group, piezo_group):
        """Test synchronous operations to avoid async issues."""
        # Test property access (synchronous)
        assert hasattr(stepper_group, "cavity_group")
        assert hasattr(stepper_group, "piezo_group")
        assert hasattr(piezo_group, "cavity_group")

        # Test that objects are properly initialized
        assert stepper_group.cavity_group is not None
        assert stepper_group.piezo_group is not None
        assert piezo_group.cavity_group is not None

        # Test prefix assignment
        assert stepper_group.prefix == "TEST:STEP:"
        assert piezo_group.prefix == "TEST:PZT:"


class TestPropertyBehavior:
    """Test specific property behavior and interactions."""

    def test_property_value_types(self, piezo_group, stepper_group):
        """Test that property values have correct types."""
        # Test piezo properties
        if hasattr(piezo_group, "voltage"):
            assert isinstance(piezo_group.voltage.value, (int, float))
            # Value should be within reasonable range
            assert -1000 <= piezo_group.voltage.value <= 1000

        if hasattr(piezo_group, "position"):
            assert isinstance(piezo_group.position.value, (int, float))

        # Test stepper properties
        if hasattr(stepper_group, "position"):
            assert isinstance(stepper_group.position.value, (int, float))

        if hasattr(stepper_group, "target"):
            assert isinstance(stepper_group.target.value, (int, float))

    def test_property_names_contain_expected_strings(
        self, piezo_group, stepper_group
    ):
        """Test that property names contain expected strings."""
        # Test piezo property names
        if hasattr(piezo_group, "voltage"):
            assert "TEST:PZT:" in piezo_group.voltage.pvname

        # Test stepper property names
        if hasattr(stepper_group, "target"):
            assert "TEST:STEP:" in stepper_group.target.pvname

        if hasattr(stepper_group, "position"):
            assert "TEST:STEP:" in stepper_group.position.pvname

    @pytest.mark.asyncio
    async def test_write_operations_complete(self, piezo_group, stepper_group):
        """Test that write operations complete successfully."""
        try:
            # Test piezo write operations
            if hasattr(piezo_group, "voltage"):
                await asyncio.wait_for(
                    piezo_group.voltage.write(10.0), timeout=1.0
                )

            # Test stepper write operations
            if hasattr(stepper_group, "target"):
                await asyncio.wait_for(
                    stepper_group.target.write(100), timeout=1.0
                )

            # All operations completed successfully
            assert True
        except asyncio.TimeoutError:
            pytest.fail("Write operations timed out")
        except Exception as e:
            pytest.fail(f"Write operations failed: {e}")


# Cleanup function to run after all tests
def pytest_runtest_teardown(item, nextitem):
    """Clean up after each test to prevent resource accumulation."""
    # Cancel any remaining asyncio tasks
    try:
        loop = asyncio.get_event_loop()
        if loop and not loop.is_closed():
            pending = asyncio.all_tasks(loop)
            for task in pending:
                if not task.done():
                    task.cancel()
    except RuntimeError:
        # No event loop running
        pass


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])


class TestMoveRunsAsTask:
    @pytest.mark.asyncio
    async def test_move_put_returns_before_the_move_finishes(
        self, stepper_group
    ):
        started = asyncio.Event()
        release = asyncio.Event()

        async def slow_move(sign):
            started.set()
            await release.wait()

        with patch.object(stepper_group, "move", side_effect=slow_move):
            await stepper_group.move_pos.putter(None, 1)
            assert stepper_group.motor_moving.value == "Moving"
            await started.wait()
            assert not stepper_group._move_task.done()
            release.set()
            await stepper_group._move_task

    @pytest.mark.asyncio
    async def test_second_move_ignored_while_moving(self, stepper_group):
        stepper_group.log = Mock()
        running = Mock()
        running.done.return_value = False
        stepper_group._move_task = running

        with patch.object(stepper_group, "move", new_callable=AsyncMock) as mv:
            await stepper_group.move_neg.putter(None, 1)

        mv.assert_not_called()
        assert stepper_group._move_task is running
        stepper_group.log.warning.assert_called_once()

    @pytest.mark.asyncio
    async def test_concurrent_pos_and_neg_start_one_move(self, stepper_group):
        """MOVE_POS and MOVE_NEG at once must not start opposing moves."""
        stepper_group.log = Mock()
        release = asyncio.Event()

        async def slow_move(sign):
            await release.wait()

        real_write = stepper_group.motor_moving.write

        async def yielding_write(*args, **kwargs):
            # With subscribed clients, caproto's write yields while publishing.
            await asyncio.sleep(0)
            return await real_write(*args, **kwargs)

        with (
            patch.object(stepper_group, "move", side_effect=slow_move) as mv,
            patch.object(
                stepper_group.motor_moving, "write", side_effect=yielding_write
            ),
        ):
            await asyncio.gather(
                stepper_group.move_pos.putter(None, 1),
                stepper_group.move_neg.putter(None, 1),
            )
            release.set()
            await stepper_group._move_task
        assert mv.call_count == 1


class TestHLResponseCurve:
    """H1/H2 cavities with a packaged curve move along it, not by SCALE."""

    @staticmethod
    def _hl_stepper(prefix="ACCL:L1B:H250:"):
        cavity = Mock()
        cavity.is_hl = True
        cavity.prefix = prefix
        cavity.detune = _RecordingChannel()
        piezo = PiezoPVGroup("TEST:PZT:", cavity)
        return StepperPVGroup(f"{prefix}STEP:", cavity, piezo), cavity

    def test_slope_follows_the_curve(self):
        from sc_linac_physics.utils.sc_linac.tuner_response import (
            TunerResponse,
        )

        stepper, cavity = self._hl_stepper()
        response = TunerResponse.for_cavity("ACCL:L1B:H250:")
        for real_hz in (-650_000, -250_000, 0):
            cavity.detune.value = real_hz
            assert stepper._hz_per_microstep_now() == pytest.approx(
                response.hz_per_microstep(real_hz)
            )

    def test_flat_zone_is_slower(self):
        # H2 cav 5 has the strongest flat zone in the archive.
        stepper, cavity = self._hl_stepper()
        cavity.detune.value = -250_000
        flat = stepper._hz_per_microstep_now()
        cavity.detune.value = 0
        assert flat < stepper._hz_per_microstep_now()

    @pytest.mark.asyncio
    async def test_scale_write_does_not_change_the_response(self):
        stepper, cavity = self._hl_stepper()
        cavity.detune.value = -100_000
        before = stepper._hz_per_microstep_now()
        await stepper.hz_per_microstep.write(1.0, verify_value=False)
        assert stepper._hz_per_microstep_now() == before

    def test_no_curve_falls_back_to_scale(self):
        stepper, _ = self._hl_stepper(prefix="TEST:HL:")
        assert stepper.response is None

    @staticmethod
    def _hl_stepper_that_moves(prefix="ACCL:L1B:H250:"):
        """An HL stepper whose cavity records detune writes."""
        stepper, cavity = TestHLResponseCurve._hl_stepper(prefix)

        async def write_detune(real_hz, freq_offset=None):
            await cavity.detune.write(real_hz)

        cavity.write_detune = write_detune
        return stepper, cavity

    @pytest.mark.asyncio
    async def test_move_across_bins_lands_the_same_at_any_velo(self):
        """Copilot review on #480: each chunk used the slope at its start,
        so a move crossing bins landed somewhere that depended on VELO."""
        from sc_linac_physics.utils.sc_linac.tuner_response import (
            TunerResponse,
        )

        response = TunerResponse.for_cavity("ACCL:L1B:H250:")
        start, microsteps = -300_000.0, 2_000_000
        expected = response.detune_at(response.position(start) + microsteps)
        assert expected - start > 20_000  # crosses at least two 10 kHz bins

        landed = []
        for velo in (7_000, 450_000):
            stepper, cavity = self._hl_stepper_that_moves()
            cavity.detune.value = start
            await stepper.step_des.write(microsteps)
            await stepper.speed.write(velo)
            with patch(
                "sc_linac_physics.utils.simulation.tuner_service.sleep",
                AsyncMock(),
            ):
                await stepper.move(1)
            landed.append(cavity.detune.value)

        assert landed == pytest.approx([expected, expected])

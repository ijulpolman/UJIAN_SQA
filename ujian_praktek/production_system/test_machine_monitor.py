from machine_monitor import MachineMonitor


def test_efficiency_high():
    machine = MachineMonitor("M1", 5)
    assert machine.calculate_efficiency(1000, 10) == "SANGAT_BAIK"


def test_efficiency_zero():
    machine = MachineMonitor("M1", 5)
    assert machine.calculate_efficiency(0, 0) == 0


def test_validate_production_success():
    machine = MachineMonitor("M2", 3)
    assert machine.validate_production(500, 5, 120) is True


def test_validate_production_negative():
    machine = MachineMonitor("M2", 3)
    assert not machine.validate_production(-1, 0, 10)


def test_validate_production_defects():
    machine = MachineMonitor("M2", 3)
    assert not machine.validate_production(100, 150, 10)


def test_validate_production_runtime():
    machine = MachineMonitor("M2", 3)
    assert not machine.validate_production(10, 0, 0)


def test_risk_detection_levels():
    old = MachineMonitor("M3", 12)
    assert old.risk_detection(95, 130) == "HIGH_RISK"
    assert old.risk_detection(85, 70) == "MEDIUM_RISK"
    assert old.risk_detection(75, 10) == "LOW_RISK"


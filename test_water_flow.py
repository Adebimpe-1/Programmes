import pytest  
from water_flow import (  
    water_column_height,  
    pressure_gain_from_water_height,  
    pressure_loss_from_pipe,  
    pressure_loss_from_fittings,  
    reynolds_number,  
    pressure_loss_from_pipe_reduction,  
    kpa_to_psi  
)  

# Test for water_column_height  
def test_water_column_height():  
    assert water_column_height(36.6, 9.1) == pytest.approx(27.5, abs=0.01)  
    assert water_column_height(10.0, 2.0) == pytest.approx(10 + (3*2)/4, abs=0.01)  
    assert water_column_height(0, 0) == 0  
    assert water_column_height(50, 25) == pytest.approx(50 + (3*25)/4, abs=0.01)  

# Test for pressure_gain_from_water_height  
def test_pressure_gain_from_water_height():  
    assert pressure_gain_from_water_height(0) == pytest.approx(0.0, abs=0.001)  
    assert pressure_gain_from_water_height(30.2) == pytest.approx(998.2 * 9.80665 * 30.2 / 1000, abs=0.1)  
    assert pressure_gain_from_water_height(50) == pytest.approx(998.2 * 9.80665 * 50 / 1000, abs=0.1)  

# Test for pressure_loss_from_pipe  
def test_pressure_loss_from_pipe():  
    assert pressure_loss_from_pipe(0.048692, 0, 0.018, 1.75) == pytest.approx(0, abs=0.01)  
    result = pressure_loss_from_pipe(0.048692, 200, 0.018, 1.75)  
    expected = -(0.018 * 200 * 998.2 * 1.75**2) / 2000  
    assert result == pytest.approx(expected, abs=0.01)  

# Test for pressure_loss_from_fittings  
def test_pressure_loss_from_fittings():  
    assert pressure_loss_from_fittings(0.0, 3) == pytest.approx(0, abs=0.001)  
    assert pressure_loss_from_fittings(1.65, 2) == pytest.approx(-0.04 * 998.2 * 1.65**2 * 2 / 2000, abs=0.001)  
    assert pressure_loss_from_fittings(1.75, 5) == pytest.approx(-0.04 * 998.2 * 1.75**2 * 5 / 2000, abs=0.001)  

# Test for reynolds_number  
def test_reynolds_number():  
    assert reynolds_number(0.048692, 0) == 0  
    result = reynolds_number(0.048692, 1.65)  
    expected = (998.2 * 0.048692 * 1.65) / 0.0010016  
    assert result == pytest.approx(expected, rel=0.01)  
    result2 = reynolds_number(0.286870, 1.75)  
    expected2 = (998.2 * 0.286870 * 1.75) / 0.0010016  
    assert result2 == pytest.approx(expected2, rel=0.01)  

# Test for pressure_loss_from_pipe_reduction  
def test_pressure_loss_from_pipe_reduction():  
    # Zero case  
    result = pressure_loss_from_pipe_reduction(0.048692, 0, 1, 0.048692)  
    expected = -(0.1 + (50/1) * (0.048692/0.048692)**4)
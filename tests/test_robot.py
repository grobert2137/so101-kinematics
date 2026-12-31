from so101.robot import Arm
from so101.transforms import FK
import pytest
import numpy as np

@pytest.mark.parametrize("test_input, expected", [
                         pytest.param([30, 0, 0, 0, 0], [305.3, -176.3, 234.3], id = "pan"), 
                         pytest.param([0, -20, 0, 0, 0], [292.9, 0, 337.4], id="lift")
                         ]
                         )
def test_dh_inputs_with_expected_tip_position(test_input, expected):
    dh = Arm.dh_from_q(test_input)
    T, _ = FK.get_frames(dh, convention= "standard")

    tip = T[:3, 3]

    assert tip == pytest.approx(expected, abs=0.1)

    



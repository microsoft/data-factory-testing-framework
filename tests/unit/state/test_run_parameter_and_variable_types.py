import pytest
from data_factory_testing_framework.state import PipelineRunVariable, RunParameter, RunParameterType


@pytest.mark.parametrize("value", ["value", 1, 1.5, True, ["value"], {"key": "value"}, None])
def test_when_run_parameter_value_has_supported_type_then_parameter_is_created(value: object) -> None:
    # Act
    parameter = RunParameter(RunParameterType.Pipeline, "parameter", value)

    # Assert
    assert parameter.value == value


@pytest.mark.parametrize("value", [(1, 2), {"value"}, object()])
def test_when_run_parameter_value_has_unsupported_type_then_type_error_is_raised(value: object) -> None:
    # Act & Assert
    with pytest.raises(TypeError, match="RunParameter 'parameter' has unsupported type"):
        RunParameter(RunParameterType.Pipeline, "parameter", value)


@pytest.mark.parametrize("value", ["value", True, ["value"], 1, None])
def test_when_variable_value_has_supported_type_then_variable_is_created(value: object) -> None:
    # Act
    variable = PipelineRunVariable("variable", value)

    # Assert
    assert variable.value == value


@pytest.mark.parametrize("value", [1.5, {"key": "value"}, (1, 2)])
def test_when_variable_value_has_unsupported_type_then_type_error_is_raised(value: object) -> None:
    # Act & Assert
    with pytest.raises(TypeError, match="PipelineRunVariable 'variable' has unsupported type"):
        PipelineRunVariable("variable", value)

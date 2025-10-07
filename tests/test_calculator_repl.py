import pytest
from unittest.mock import Mock, patch, MagicMock
from decimal import Decimal
from app.calculator_repl import calculator_repl, CalculatorREPL
from app.exceptions import OperationError, ValidationError


# ========================================
# Basic REPL Initialization Tests
# ========================================

def test_repl_initialization():
    """Test CalculatorREPL initialization."""
    repl = CalculatorREPL()
    assert repl.calc is not None
    assert len(repl.calc.observers) == 2
    assert repl.running == True


# ========================================
# Display Methods Tests
# ========================================

@patch('builtins.print')
def test_display_welcome(mock_print):
    """Test welcome message display."""
    repl = CalculatorREPL()
    repl.display_welcome()
    
    assert mock_print.called
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Calculator REPL' in calls_text


@patch('builtins.print')
def test_display_help(mock_print):
    """Test help message display."""
    repl = CalculatorREPL()
    repl.display_help()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'AVAILABLE COMMANDS' in calls_text
    assert 'add' in calls_text


@patch('builtins.print')
def test_display_history_with_entries(mock_print):
    """Test displaying history with entries."""
    repl = CalculatorREPL()
    repl.calc.set_operation(Mock(execute=lambda a, b: a + b, __str__=lambda s: "Addition"))
    repl.calc.perform_operation(2, 3)
    
    repl.display_history()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'CALCULATION HISTORY' in calls_text


# ========================================
# Exit Handler Tests
# ========================================

@patch('builtins.print')
def test_handle_exit_success(mock_print):
    """Test successful exit with history save."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.handle_exit()
        
        assert repl.running == False
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'History saved successfully' in calls_text or 'saved successfully' in calls_text
        assert 'Goodbye' in calls_text


@patch('builtins.print')
def test_handle_exit_save_failure(mock_print):
    """Test exit when history save fails."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history', side_effect=Exception("Save failed")):
        repl.handle_exit()
        
        assert repl.running == False
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'Could not save history' in calls_text


# ========================================
# History Command Tests
# ========================================

@patch('builtins.print')
def test_handle_history_command_history(mock_print):
    """Test 'history' command."""
    repl = CalculatorREPL()
    result = repl.handle_history_command('history')
    
    assert result == True
    assert mock_print.called


@patch('builtins.print')
def test_handle_history_command_clear(mock_print):
    """Test 'clear' command."""
    repl = CalculatorREPL()
    repl.calc.set_operation(Mock(execute=lambda a, b: a + b, __str__=lambda s: "Addition"))
    repl.calc.perform_operation(2, 3)
    
    result = repl.handle_history_command('clear')
    
    assert result == True
    assert len(repl.calc.history) == 0
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'History cleared' in calls_text or 'cleared' in calls_text


@patch('builtins.print')
def test_handle_history_command_undo_success(mock_print):
    """Test 'undo' command with successful undo."""
    repl = CalculatorREPL()
    repl.calc.set_operation(Mock(execute=lambda a, b: a + b, __str__=lambda s: "Addition"))
    repl.calc.perform_operation(2, 3)
    
    result = repl.handle_history_command('undo')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'undone' in calls_text.lower()


@patch('builtins.print')
def test_handle_history_command_undo_nothing(mock_print):
    """Test 'undo' command when nothing to undo."""
    repl = CalculatorREPL()
    
    result = repl.handle_history_command('undo')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Nothing to undo' in calls_text or 'Nothing' in calls_text


@patch('builtins.print')
def test_handle_history_command_redo_success(mock_print):
    """Test 'redo' command with successful redo."""
    repl = CalculatorREPL()
    repl.calc.set_operation(Mock(execute=lambda a, b: a + b, __str__=lambda s: "Addition"))
    repl.calc.perform_operation(2, 3)
    repl.calc.undo()
    
    result = repl.handle_history_command('redo')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'redone' in calls_text.lower()


@patch('builtins.print')
def test_handle_history_command_redo_nothing(mock_print):
    """Test 'redo' command when nothing to redo."""
    repl = CalculatorREPL()
    
    result = repl.handle_history_command('redo')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Nothing to redo' in calls_text or 'Nothing' in calls_text


def test_handle_history_command_unknown():
    """Test handle_history_command with unknown command."""
    repl = CalculatorREPL()
    result = repl.handle_history_command('unknown')
    
    assert result == False


# ========================================
# File Command Tests
# ========================================

@patch('builtins.print')
def test_handle_file_command_save_success(mock_print):
    """Test 'save' command with successful save."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        result = repl.handle_file_command('save')
        
        assert result == True
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'History saved successfully' in calls_text or 'saved successfully' in calls_text


@patch('builtins.print')
def test_handle_file_command_save_failure(mock_print):
    """Test 'save' command with save failure."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history', side_effect=Exception("Save failed")):
        result = repl.handle_file_command('save')
        
        assert result == True
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'Error saving history' in calls_text


@patch('builtins.print')
def test_handle_file_command_load_success(mock_print):
    """Test 'load' command with successful load."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'load_history'):
        result = repl.handle_file_command('load')
        
        assert result == True
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'History loaded successfully' in calls_text or 'loaded successfully' in calls_text


@patch('builtins.print')
def test_handle_file_command_load_failure(mock_print):
    """Test 'load' command with load failure."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'load_history', side_effect=Exception("Load failed")):
        result = repl.handle_file_command('load')
        
        assert result == True
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'Error loading history' in calls_text


def test_handle_file_command_unknown():
    """Test handle_file_command with unknown command."""
    repl = CalculatorREPL()
    result = repl.handle_file_command('unknown')
    
    assert result == False


# ========================================
# Operation Input Tests
# ========================================

@patch('builtins.input', side_effect=['5', '3'])
@patch('builtins.print')
def test_get_operation_inputs_valid(mock_print, mock_input):
    """Test getting valid operation inputs."""
    repl = CalculatorREPL()
    a, b = repl.get_operation_inputs()
    
    assert a == '5'
    assert b == '3'


@patch('builtins.input', side_effect=['cancel'])
@patch('builtins.print')
def test_get_operation_inputs_cancel_first(mock_print, mock_input):
    """Test canceling at first input."""
    repl = CalculatorREPL()
    a, b = repl.get_operation_inputs()
    
    assert a is None
    assert b is None
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'cancelled' in calls_text.lower()


@patch('builtins.input', side_effect=['5', 'cancel'])
@patch('builtins.print')
def test_get_operation_inputs_cancel_second(mock_print, mock_input):
    """Test canceling at second input."""
    repl = CalculatorREPL()
    a, b = repl.get_operation_inputs()
    
    assert a is None
    assert b is None
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'cancelled' in calls_text.lower()


# ========================================
# Operation Handler Tests
# ========================================

@patch('builtins.input', side_effect=['2', '3'])
@patch('builtins.print')
def test_handle_operation_add(mock_print, mock_input):
    """Test handling addition operation."""
    repl = CalculatorREPL()
    result = repl.handle_operation('add')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '5' in calls_text


@patch('builtins.input', side_effect=['10', '2'])
@patch('builtins.print')
def test_handle_operation_subtract(mock_print, mock_input):
    """Test handling subtraction operation."""
    repl = CalculatorREPL()
    result = repl.handle_operation('subtract')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '8' in calls_text


@patch('builtins.input', side_effect=['4', '5'])
@patch('builtins.print')
def test_handle_operation_multiply(mock_print, mock_input):
    """Test handling multiplication operation."""
    repl = CalculatorREPL()
    result = repl.handle_operation('multiply')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '20' in calls_text or '2E+1' in calls_text or '2.0E+1' in calls_text


@patch('builtins.input', side_effect=['10', '2'])
@patch('builtins.print')
def test_handle_operation_divide(mock_print, mock_input):
    """Test handling division operation."""
    repl = CalculatorREPL()
    result = repl.handle_operation('divide')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '5' in calls_text


@patch('builtins.input', side_effect=['2', '3'])
@patch('builtins.print')
def test_handle_operation_power(mock_print, mock_input):
    """Test handling power operation."""
    repl = CalculatorREPL()
    result = repl.handle_operation('power')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '8' in calls_text


@patch('builtins.input', side_effect=['16', '2'])
@patch('builtins.print')
def test_handle_operation_root(mock_print, mock_input):
    """Test handling root operation."""
    repl = CalculatorREPL()
    result = repl.handle_operation('root')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '4' in calls_text


@patch('builtins.input', side_effect=['cancel'])
@patch('builtins.print')
def test_handle_operation_cancelled(mock_print, mock_input):
    """Test handling operation when user cancels."""
    repl = CalculatorREPL()
    result = repl.handle_operation('add')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'cancelled' in calls_text.lower()


@patch('builtins.input', side_effect=['invalid', '3'])
@patch('builtins.print')
def test_handle_operation_validation_error(mock_print, mock_input):
    """Test handling operation with validation error."""
    repl = CalculatorREPL()
    result = repl.handle_operation('add')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Error' in calls_text


@patch('builtins.input', side_effect=['10', '0'])
@patch('builtins.print')
def test_handle_operation_operation_error(mock_print, mock_input):
    """Test handling operation with operation error (division by zero)."""
    repl = CalculatorREPL()
    result = repl.handle_operation('divide')
    
    assert result == True
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Error' in calls_text


@patch('builtins.input', side_effect=['2', '3'])
@patch('builtins.print')
def test_handle_operation_unexpected_error(mock_print, mock_input):
    """Test handling operation with unexpected error."""
    repl = CalculatorREPL()
    
    with patch('app.operations.OperationFactory.create_operation', side_effect=Exception("Unexpected")):
        result = repl.handle_operation('add')
        
        assert result == True
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'error' in calls_text.lower()


def test_handle_operation_unknown_command():
    """Test handle_operation with unknown command."""
    repl = CalculatorREPL()
    result = repl.handle_operation('unknown')
    
    assert result == False


# ========================================
# Process Command Tests
# ========================================

@patch('builtins.print')
def test_process_command_empty(mock_print):
    """Test processing empty command."""
    repl = CalculatorREPL()
    repl.process_command('')
    
    mock_print.assert_not_called()


@patch('builtins.print')
def test_process_command_help(mock_print):
    """Test processing help command."""
    repl = CalculatorREPL()
    repl.process_command('help')
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'AVAILABLE COMMANDS' in calls_text


@patch('builtins.print')
def test_process_command_exit(mock_print):
    """Test processing exit command."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.process_command('exit')
        
        assert repl.running == False


@patch('builtins.print')
def test_process_command_history(mock_print):
    """Test processing history command."""
    repl = CalculatorREPL()
    repl.process_command('history')
    
    assert mock_print.called


@patch('builtins.print')
def test_process_command_save(mock_print):
    """Test processing save command."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.process_command('save')
        
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'saved' in calls_text.lower()


@patch('builtins.input', side_effect=['2', '3'])
@patch('builtins.print')
def test_process_command_operation(mock_print, mock_input):
    """Test processing operation command."""
    repl = CalculatorREPL()
    repl.process_command('add')
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text


@patch('builtins.print')
def test_process_command_unknown(mock_print):
    """Test processing unknown command."""
    repl = CalculatorREPL()
    repl.process_command('invalid_command')
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Unknown command' in calls_text


@patch('builtins.print')
def test_process_command_case_insensitive(mock_print):
    """Test that commands are case insensitive."""
    repl = CalculatorREPL()
    repl.process_command('HELP')
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'AVAILABLE COMMANDS' in calls_text


@patch('builtins.print')
def test_process_command_with_whitespace(mock_print):
    """Test that commands with whitespace are trimmed."""
    repl = CalculatorREPL()
    repl.process_command('  help  ')
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'AVAILABLE COMMANDS' in calls_text


# ========================================
# Main Run Loop Tests
# ========================================

@patch('builtins.input', side_effect=['exit'])
@patch('builtins.print')
def test_run_exit(mock_print, mock_input):
    """Test running REPL and exiting."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.run()
        
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'Calculator REPL' in calls_text
        assert 'Goodbye' in calls_text


@patch('builtins.input', side_effect=['help', 'exit'])
@patch('builtins.print')
def test_run_help_then_exit(mock_print, mock_input):
    """Test running REPL with help command then exit."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.run()
        
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'AVAILABLE COMMANDS' in calls_text


@patch('builtins.input', side_effect=[KeyboardInterrupt, 'exit'])
@patch('builtins.print')
def test_run_keyboard_interrupt(mock_print, mock_input):
    """Test handling KeyboardInterrupt (Ctrl+C)."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.run()
        
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'cancelled' in calls_text.lower()


@patch('builtins.input', side_effect=EOFError())
@patch('builtins.print')
def test_run_eof_error(mock_print, mock_input):
    """Test handling EOFError (Ctrl+D)."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.run()
        
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'terminated' in calls_text.lower() or 'Exiting' in calls_text


@patch('builtins.input', side_effect=[Exception("Test error"), 'exit'])
@patch('builtins.print')
def test_run_unexpected_error(mock_print, mock_input):
    """Test handling unexpected error in main loop."""
    repl = CalculatorREPL()
    
    with patch.object(repl.calc, 'save_history'):
        repl.run()
        
        calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
        assert 'Error' in calls_text or 'error' in calls_text


# ========================================
# calculator_repl() Function Tests
# ========================================

@patch('builtins.input', side_effect=['exit'])
@patch('builtins.print')
def test_calculator_repl_function_exit(mock_print, mock_input):
    """Test the calculator_repl() function with exit command."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'saved' in calls_text.lower()
    assert 'Goodbye' in calls_text


@patch('builtins.input', side_effect=['help', 'exit'])
@patch('builtins.print')
def test_calculator_repl_function_help(mock_print, mock_input):
    """Test the calculator_repl() function with help command."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'AVAILABLE COMMANDS' in calls_text


@patch('builtins.input', side_effect=['add', '2', '3', 'exit'])
@patch('builtins.print')
def test_calculator_repl_function_addition(mock_print, mock_input):
    """Test the calculator_repl() function with addition."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '5' in calls_text


@patch('app.calculator_repl.CalculatorREPL')
@patch('builtins.print')
@patch('logging.error')
def test_calculator_repl_function_fatal_error(mock_log_error, mock_print, mock_repl_class):
    """Test the calculator_repl() function with fatal error."""
    mock_repl_instance = Mock()
    mock_repl_instance.run.side_effect = Exception("Fatal error")
    mock_repl_class.return_value = mock_repl_instance
    
    with pytest.raises(Exception, match="Fatal error"):
        calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Fatal error' in calls_text
    mock_log_error.assert_called()


# ========================================
# Integration Tests
# ========================================

@patch('builtins.input', side_effect=['add', '2', '3', 'history', 'clear', 'exit'])
@patch('builtins.print')
def test_full_workflow(mock_print, mock_input):
    """Test a full workflow: add, show history, clear, exit."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '5' in calls_text or 'HISTORY' in calls_text
    assert 'cleared' in calls_text.lower()


@patch('builtins.input', side_effect=['add', '5', '3', 'undo', 'redo', 'exit'])
@patch('builtins.print')
def test_undo_redo_workflow(mock_print, mock_input):
    """Test undo/redo workflow."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '8' in calls_text or 'undone' in calls_text.lower()
    assert 'undone' in calls_text.lower()
    assert 'redone' in calls_text.lower()


@patch('builtins.input', side_effect=['multiply', '4', '5', 'save', 'exit'])
@patch('builtins.print')
def test_save_workflow(mock_print, mock_input):
    """Test workflow with save operation."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '20' in calls_text or '2E+1' in calls_text or '2.0E+1' in calls_text
    assert 'saved' in calls_text.lower()


@patch('builtins.input', side_effect=['divide', '10', '2', 'subtract', '8', '3', 'history', 'exit'])
@patch('builtins.print')
def test_multiple_operations_workflow(mock_print, mock_input):
    """Test workflow with multiple operations."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '5' in calls_text
    assert 'HISTORY' in calls_text or 'history' in calls_text.lower()


@patch('builtins.input', side_effect=['power', '2', '8', 'root', '256', '2', 'exit'])
@patch('builtins.print')
def test_power_and_root_workflow(mock_print, mock_input):
    """Test workflow with power and root operations."""
    calculator_repl()
    
    calls_text = ' '.join(str(c) for c in mock_print.call_args_list)
    assert 'Result' in calls_text
    assert '256' in calls_text or '16' in calls_text
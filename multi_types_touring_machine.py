
#N-TYPES INPUT: T_INPUT=[['#',0,0,1,0,'#'],['#',0,0,1,0,'#'],...]
import sys


T_INPUT=[['#',0,0,1,0,'#'],['#',0,0,1,0,'#'],['#',0,0,1,0,'#']]

STATE=0
VALUE=1
MOVE=2

INITIAL_HEAD_POSITION=1
INITIAL_STATE='q_0'



class TouringMachine():
    def __init__(self):
        self.head_position=INITIAL_HEAD_POSITION
        self.tape_result=['#',0,0,0,0,'#']

    def get_value(self):
        return self.tape_result[self.head_position]
    
    def get_head_position(self):
        return self.head_position

    def set_value(self, value):
        self.tape_result[self.head_position]=value

    def left(self):
        self.head_position-=1

    def right(self):
        self.head_position+=1

    def show_current_state(self):
        print(f'Result tape: {self.tape_result}')
        print(f'Current head position: {self.head_position}')


def run():

    current_state=INITIAL_STATE
    head_position=INITIAL_HEAD_POSITION
    step(current_state, head_position)

def step(current_state, head_position):

    # Read current state
    current_value=tm.get_value()
    input_key = (current_state, current_value)

    # Find if rule exists
    if input_key in transition_functions:
        transacton_function=transition_functions[input_key]
    else:
        tm.show_current_state()
        print(f"HALT: No transition defined. ({input_key})")
        sys.exit(1)

    # Execute defined operation
    ## Write value
    print(f'Executing transformation {transacton_function}.')
    ### Set current state.
    current_state=transacton_function[STATE]
    ### Set value on Result tape to value from transformation.
    tm.tape_result[head_position]=transacton_function[VALUE]
    ### Move head to position accroding transformation
    if transacton_function[MOVE] == 'R':
        tm.right()
    elif transacton_function[MOVE] == 'L':
        tm.left()
    else:
        print('Staying on current position.')

    tm.show_current_state()
    # Recursion to call same functionality again, until stop. 

    step(current_state, tm.head_position)

tm = TouringMachine()

# First start with 2 multiplicnts only, another one will be operating with result of this 2
    #T_INPUT[0] X T_INPUT[1]
    # Transition function
    ## Move to right sight of result tape
transition_functions={
    # Move to right side on tape (move until # than move one back = last number) - not changing anything
    ('q_0',1):('q_0',1,'R'),
    ('q_0',0):('q_0',0,'R'),
    ## If symbol is # than moving back to left
    ('q_0','#'):('q_1','#','L'),
    # If symbol in q_1 is 1 set it to 0 and move to left (repeat), if symbol is 0 than Stop 
    ('q_1',1):('q_1',0,'L'),
    ('q_1',0):('q_2',1,'S'),
    # Increment +1 is done.

} 

run()
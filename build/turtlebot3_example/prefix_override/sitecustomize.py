import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/anil/Downloads/TURTLEBOT3_MODEL/install/turtlebot3_example'

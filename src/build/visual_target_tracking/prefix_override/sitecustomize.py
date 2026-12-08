import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/relvixx/Autonomous Vision-Based Target Tracking/src/install/visual_target_tracking'

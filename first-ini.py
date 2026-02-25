import rospy
from clover import srv
from std_srvs.srv import Trigger
import math
f = file_write = open('output.txt', 'a')

rospy.init_node('flight')

get_telemetry = rospy.ServiceProxy('get_telemetry', srv.GetTelemetry)
navigate = rospy.ServiceProxy('navigate', srv.Navigate)
navigate_global = rospy.ServiceProxy('navigate_global', srv.NavigateGlobal)
set_position = rospy.ServiceProxy('set_position', srv.SetPosition)
set_velocity = rospy.ServiceProxy('set_velocity', srv.SetVelocity)
set_attitude = rospy.ServiceProxy('set_attitude', srv.SetAttitude)
set_rates = rospy.ServiceProxy('set_rates', srv.SetRates)
land = rospy.ServiceProxy('land', Trigger)

start = get_telemetry()
print('Start point global position: lat={}, lon={}'.format(start.lat, start.lon))

ans = int(input('should I write a log txt file with coordinates? yes - 1, no - 2:   '))

if ans == 1:
    f.write("===========================\n")
    f.write("start writing new data\n")
    while ans == 1:

        start = get_telemetry()
        print('point global position: lat={}, lon={}'.format(start.lat, start.lon), file=f)
        print('point global position: lat={}, lon={}'.format(start.lat, start.lon))
        ans = int(input('would you remake GPS point? yes - 1, no - 2:   '))

    f.close()
    exit()


while ans < 3:

    start = get_telemetry()
    print('point global position: lat={}, lon={}'.format(start.lat, start.lon))
    ans = int(input('would you remake GPS point? yes - 1 or 2, no - 3+:   '))

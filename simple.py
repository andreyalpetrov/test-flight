import rospy
from sensor_msgs.msg import NavSatFix

def gps_callback(msg):
    lat = msg.latitude
    lon = msg.longitude
    alt = msg.altitude
    rospy.loginfo("Lat: {:.6f}, Lon: {:.6f}, Alt: {:.2f}".format(lat, lon, alt))


rospy.init_node('gps_listener', anonymous=True)

rospy.Subscriber('/mavros/global_position/raw/fix', NavSatFix, gps_callback)
rospy.spin()

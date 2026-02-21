# models/tracking_model.py

from datetime import datetime


class TrackingModel:

    def __init__(self, route_id, transport_type,
                 latitude, longitude, speed):

        self.route_id = route_id
        self.transport_type = transport_type
        self.latitude = latitude
        self.longitude = longitude
        self.speed = speed
        self.last_updated = datetime.utcnow()

    def to_dict(self):
        return {
            "routeId": self.route_id,
            "type": self.transport_type,
            "latitude": self.latitude,
            "longitude": self.longitude,
            "speed": self.speed,
            "lastUpdated": self.last_updated
        }
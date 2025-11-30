from rest_framework import serializers
class RouteRequestSerializer(serializers.Serializer):
    start_location = serializers.CharField(max_length=255)
    finish_location = serializers.CharField(max_length=255)
class FuelStopSerializer(serializers.Serializer):
    station_name = serializers.CharField()
    address = serializers.CharField()
    latitude = serializers.FloatField()
    longitude = serializers.FloatField()
    fuel_price = serializers.FloatField()
    fuel_required = serializers.FloatField()
    cost = serializers.FloatField()
class RouteResponseSerializer(serializers.Serializer):
    total_distance = serializers.FloatField()
    total_fuel_cost = serializers.FloatField()
    fuel_stops = FuelStopSerializer(many=True)
    map_data = serializers.DictField()
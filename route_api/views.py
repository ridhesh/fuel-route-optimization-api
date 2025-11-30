from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RouteRequestSerializer, RouteResponseSerializer
from .utils import RouteUtils, MapBoxClient

class RoutePlannerView(APIView):
    def post(self, request):
        serializer = RouteRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        start_location = serializer.validated_data['start_location']
        finish_location = serializer.validated_data['finish_location']

        map_client = MapBoxClient()
        start_lat, start_lng = map_client.geocode_address(start_location)
        end_lat, end_lng = map_client.geocode_address(finish_location)

        if not start_lat or not end_lat:
            return Response({"error": "Could not find locations"}, status=status.HTTP_400_BAD_REQUEST)

        route_data = map_client.get_route(start_lng, start_lat, end_lng, end_lat)
        
        if not route_data or 'routes' not in route_data or not route_data['routes']:
            return Response({"error": "Could not calculate route"}, status=status.HTTP_400_BAD_REQUEST)

        distance_meters = route_data['routes'][0]['distance']
        distance_miles = distance_meters * 0.000621371
        
        fuel_stations = RouteUtils.load_fuel_stations()
        max_range = 500
        mpg = 10
        
        fuel_stops = []
        total_fuel_cost = 0
        
        # If distance is less than max range, no stops needed
        if distance_miles <= max_range:
            total_fuel_used = distance_miles / mpg
            # Find cheapest station near start
            station = RouteUtils.find_cheapest_station(start_lat, start_lng, fuel_stations)
            fuel_price = station.price if station else 4.0
            total_fuel_cost = total_fuel_used * fuel_price
        else:
            # Calculate optimal fuel stops based on 500-mile range
            remaining_distance = distance_miles
            current_position_lat = start_lat
            current_position_lng = start_lng
            
            while remaining_distance > max_range * 0.8:  # Refuel at 80% of max range
                # Calculate next stop position
                progress_ratio = 1 - (remaining_distance / distance_miles)
                next_stop_lat = start_lat + (end_lat - start_lat) * progress_ratio
                next_stop_lng = start_lng + (end_lng - start_lng) * progress_ratio
                
                # Find cheapest station near this position
                station = RouteUtils.find_cheapest_station(next_stop_lat, next_stop_lng, fuel_stations, max_distance=75)
                
                if station:
                    fuel_needed = 30.0  # Refill to full tank
                    stop_cost = fuel_needed * station.price
                    total_fuel_cost += stop_cost
                    
                    fuel_stops.append({
                        'station_name': station.name,
                        'address': station.address,
                        'latitude': round(station.lat, 4),
                        'longitude': round(station.lng, 4),
                        'fuel_price': round(station.price, 2),
                        'fuel_required': round(fuel_needed, 2),
                        'cost': round(stop_cost, 2),
                        'stop_number': len(fuel_stops) + 1,
                        'distance_from_start': round(progress_ratio * distance_miles, 1)
                    })
                else:
                    # Use average price if no station found
                    fuel_needed = 30.0
                    stop_cost = fuel_needed * 4.0
                    total_fuel_cost += stop_cost
                    
                    fuel_stops.append({
                        'station_name': "Recommended Fuel Stop",
                        'address': f"Along route at {round(next_stop_lat, 4)}, {round(next_stop_lng, 4)}",
                        'latitude': round(next_stop_lat, 4),
                        'longitude': round(next_stop_lng, 4),
                        'fuel_price': 4.0,
                        'fuel_required': round(fuel_needed, 2),
                        'cost': round(stop_cost, 2),
                        'stop_number': len(fuel_stops) + 1,
                        'distance_from_start': round(progress_ratio * distance_miles, 1)
                    })
                
                remaining_distance -= 400  # Move 400 miles forward

        response_data = {
            'total_distance': round(distance_miles, 2),
            'total_fuel_cost': round(total_fuel_cost, 2),
            'fuel_stops': fuel_stops,
            'vehicle_info': {
                'max_range_miles': max_range,
                'mpg': mpg,
                'fuel_capacity_gallons': 50
            },
            'route_summary': {
                'start': f"{round(start_lat, 4)}, {round(start_lng, 4)}",
                'end': f"{round(end_lat, 4)}, {round(end_lng, 4)}",
                'fuel_stops_count': len(fuel_stops)
            }
        }

        return Response(response_data)
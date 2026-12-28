def pump_status(moisture):
    if moisture < 30:
        return "ON"
    return "OFF"

if __name__ == "__main__":
    for moisture in [20, 30, 45]:
        print(f"Moisture: {moisture}% | Pump: {pump_status(moisture)}")
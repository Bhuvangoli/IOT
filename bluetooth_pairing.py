{
    echo "power on"
    sleep 1

    echo "agent on"
    sleep 1

    echo "default-agent"
    sleep 1

    echo "discoverable on"
    sleep 1

    echo "scan on"
    sleep 1

    sleep 20

} | bluetoothctl


# run on both Raspberry Pi's
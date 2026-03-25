import sys
from datetime import datetime

def get_date(date_str):
    return datetime.strptime(date_str, "%m/%d/%Y")

def format_date(d):
    return f"{d.month}/{d.day}/{d.year}"

def anteaterbnb(script):
    bedrooms = []
    reservations = []
    conf_number = 1

    for line in script.splitlines():
        line = line.strip()
        if not line:
            continue

        parts = line.split()
        cmd = parts[0].upper()

        if cmd == 'NB':
            room = parts[1]
            if room in bedrooms:
                print(f"Sorry, can't add room {room} again; it's already on the list.")
            else:
                bedrooms.append(room)

        elif cmd == 'LB':
            print(f"Number of bedrooms in service:  {len(bedrooms)}")
            print("------------------------------------")
            for room in bedrooms:
                print(room)

        elif cmd == 'PL':
            print(line[2:].strip())

        elif cmd == 'DB':
            room = parts[1]
            if room not in bedrooms:
                print(f"Sorry, can't delete room {room}; it is not in service now")
            else:
                cancelled_confs = []
                remaining_reservations = []
                for res in reservations:
                    if res['room'] == room:
                        print(f"Deleting room {room} forces cancellation of this reservation:")
                        print(f"{res['guest']} arriving {format_date(res['arrive'])} and departing {format_date(res['depart'])} (Conf. #{res['conf']})")
                        cancelled_confs.append(res['conf'])
                    else:
                        remaining_reservations.append(res)
                reservations = remaining_reservations
                if cancelled_confs:
                    conf_number = min(cancelled_confs)
                bedrooms.remove(room)

        elif cmd == 'RR':
            room = parts[1]
            arr_str = parts[2]
            dep_str = parts[3]
            guest = " ".join(parts[4:])
            arr = get_date(arr_str)
            dep = get_date(dep_str)

            if room not in bedrooms:
                print(f"Sorry; can't reserve room {room}; room not in service")
            elif arr > dep:
                print(f"Sorry, can't reserve room {room}  ({arr_str} to {dep_str});")
                print("can't leave before you arrive.")
            elif arr == dep:
                print(f"Sorry, can't reserve room {room}  ({arr_str} to {dep_str});")
                print("can't arrive and leave on the same day.")
            else:
                conflict = False
                for res in reservations:
                    if res['room'] == room:
                        if arr < res['depart'] and dep > res['arrive']:
                            print(f"Sorry, can't reserve room {room} ({arr_str} to {dep_str});")
                            print(f"it's already booked (Conf. #{res['conf']})")
                            conflict = True
                            break

                if not conflict:
                    res_dict = {'conf': conf_number, 'room': room, 'arrive': arr, 'depart': dep, 'guest': guest}
                    reservations.append(res_dict)
                    print(f"Reserving room {room} for {guest} -- Confirmation #{conf_number}")
                    print(f"(arriving {arr_str}, departing {dep_str})")
                    conf_number += 1

        elif cmd == 'LR':
            print(f"Number of reservations:  {len(reservations)}")
            print("No.\tRm.\tArrive\t\tDepart\t\tGuest")
            print("------------------------------------------------")
            for res in reservations:
                print(f"{res['conf']}\t{res['room']}\t{format_date(res['arrive'])}\t{format_date(res['depart'])}\t{res['guest']}")

        elif cmd == 'DR':
            conf_to_delete = int(parts[1])
            found = False
            for i in range(len(reservations)):
                if reservations[i]['conf'] == conf_to_delete:
                    reservations.pop(i)
                    found = True
                    break
            if not found:
                print(f"Sorry, can't cancel reservation; no confirmation number {conf_to_delete}")

        elif cmd == 'RB':
            room = parts[1]
            print(f"Reservations for room {room}:")
            for res in reservations:
                if res['room'] == room:
                    print(f"   {format_date(res['arrive']):>10} to {format_date(res['depart']):>10}:  {res['guest']}")

        elif cmd == 'RG':
            guest_name = " ".join(parts[1:])
            print(f"Reservations for {guest_name}:")
            for res in reservations:
                if res['guest'] == guest_name:
                    print(f"   {format_date(res['arrive']):>10} to {format_date(res['depart']):>10}:  room {res['room']}")

        elif cmd == 'LA':
            date = get_date(parts[1])
            print(f"Guests arriving on {parts[1]}:")
            for res in reservations:
                if res['arrive'] == date:
                    print(f"   {res['guest']} (room {res['room']})")

        elif cmd == 'LD':
            date = get_date(parts[1])
            print(f"Guests departing on {parts[1]}:")
            for res in reservations:
                if res['depart'] == date:
                    print(f"   {res['guest']} (room {res['room']})")

        elif cmd == 'LF':
            start, end = get_date(parts[1]), get_date(parts[2])
            print(f"Bedrooms free between {parts[1]} to {parts[2]}:")
            for room in bedrooms:
                has_conflict = False
                for res in reservations:
                    if res['room'] == room and start < res['depart'] and end > res['arrive']:
                        has_conflict = True
                        break
                if not has_conflict:
                    print(f"   {room}")

        elif cmd == 'LO':
            start, end = get_date(parts[1]), get_date(parts[2])
            print(f"Bedrooms occupied between {parts[1]} to {parts[2]}:")
            for room in bedrooms:
                has_conflict = False
                for res in reservations:
                    if res['room'] == room and start < res['depart'] and end > res['arrive']:
                        has_conflict = True
                        break
                if has_conflict:
                    print(f"   {room}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", encoding="utf-8") as f:

            file_content = f.read()
            anteaterbnb(file_content)
                      
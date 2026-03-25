from collections import namedtuple

Vaulter = namedtuple('Vaulter', 'i_height s_height i_speed s_speed')

def week_1():
    height = int(input("Please enter the pole vaulter's height: \n"))
    max_speed = float(input("Please enter the pole vaulter's maximum running speed: \n"))
    return height, max_speed


def week_2(height, maximum_speed):
    standard_height = height * 0.0254
    standard_maximum_speed = maximum_speed * 0.44704
    return standard_height, standard_maximum_speed 


def week_3(i_height, s_height, i_speed, s_speed):
    vaulter_list = [[i_height, s_height], [i_speed, s_speed]]

    vaulter_dict = {
        "i_height": i_height,
        "s_height": s_height,
        "i_speed": i_speed,
        "s_speed": s_speed
    }

    vaulter_namedtuple = Vaulter(i_height, s_height, i_speed, s_speed)

    return vaulter_list, vaulter_dict, vaulter_namedtuple


def week_4(vaulter):
    g = 9.8

    if type(vaulter) == dict:
        s_height = vaulter["s_height"]
        s_speed = vaulter["s_speed"]

    elif isinstance(vaulter, tuple):
        s_height = vaulter.s_height
        s_speed = vaulter.s_speed

    elif type(vaulter) == list:
        s_height = vaulter[0][1]
        s_speed = vaulter[1][1]

    jump_height = (1/2) * (s_speed ** 2) / g + s_height

    return jump_height
    

def week_5(applicants):
    scores = []

    for i in range(applicants):
        height, speed = week_1()
        scores.append([height, speed])

    return scores


def week_6(scores):
    vaulters = []

    for i_height, i_speed in scores:
        s_height, s_speed = week_2(i_height, i_speed)

        vaulter_list, vaulter_dict, vaulter_namedtuple = week_3(i_height, s_height, i_speed, s_speed)

        vaulters.append([vaulter_list, vaulter_dict, vaulter_namedtuple])

    return vaulters 

def week_7(vaulters, cutoff):
    team_members = []

    for vaulter in vaulters:
        jump_height = week_4(vaulter)

        if jump_height >= cutoff:
            team_members.append(vaulter)

    return team_members


def week_8(vaulters):
    report = []

    for vaulter in vaulters:
        jump_height = week_4(vaulter)

        height = vaulter["i_height"]
        speed = vaulter["i_speed"]

        report.append(f"Applicant's height {height}, Applicant's vaulting speed: {speed}, Applicant's estimated jump_height: {jump_height}")

    return report


def week_9(vaulter_file, cutoff):
    scores = []

    with open(vaulter_file) as file:
        for line in file:
            height, speed = line.strip().split(",")
            scores.append([float(height), float(speed)])

    vaulters = week_6(scores)

    team_members = week_7([v[1] for v in vaulters], cutoff)

    file_report = week_8(team_members)

    return file_report


def week_10(report):
    return sorted([line.split(":")[-1].strip() for line in report], reverse=True)


if __name__ == "__main__":
    ti_height, ti_speed = week_1()
    print("Test week 1 ti_height:", ti_height)
    print("Test week 1 ti_speed:", ti_speed)
    print()

    ts_height, ts_speed = week_2(ti_height, ti_speed)
    print("Test week 2 ts_height:", ts_height)
    print("Test week 2 ts_speed:", ts_speed)
    print()

    tv_list, tv_dict, tv_namedtuple = week_3(ti_height, ts_height, ti_speed, ts_speed)
    print("Test week 3 tv_list:", tv_list)
    print("Test week 3 tv_dict:", tv_dict)
    print("Test week 3 tv_namedtuple:", tv_namedtuple)
    print()

    l_j_height = week_4(tv_list)
    d_j_height = week_4(tv_dict)
    n_j_height = week_4(tv_namedtuple)
    print("Test week 4 l_j_height:", l_j_height) 
    print("Test week 4 tv_dict:", tv_dict)
    print("Test week 4 tv_namedtuple:", tv_namedtuple)
    print()

    applicant_num = int(input("Please enter the number of applicants you would like to test: \n"))
    app_list = week_5(applicant_num)
    for i, app in enumerate(app_list):
        print(f"Testing week 5 applicant {i}: {app}")
    print()

    sc_list = week_6(app_list)
    for j, appl in enumerate(sc_list):
        print(f"testing week 6 number {j}: \n\tlist: {appl[0]}\n\tdict: {appl[1]}\n\tamedtuple: {appl[2]}")
    print()

    cutoff_test = int(input("Please enter a value to test cutoff for week 7: \n"))
    test_team_members = week_7([sc[1] for sc in sc_list], cutoff_test)
    print("Test week 7:", test_team_members)
    print()

    test_r = week_8(test_team_members)
    for k, mem in enumerate(test_r):
        print(f"Test week 8 member {k}: {mem}\n")
    print()

    test_f = week_9("vaulter_test_file.txt", cutoff_test)
    print("Testing week 9:")
    for f in test_f:
        print('\t', f)
    print()

    test_s = week_10(test_f)
    print("Test week 10:", test_s)

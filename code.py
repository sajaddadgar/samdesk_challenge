def is_safe(report: list[int]) -> bool:
    difference = [report[i + 1] - report[i] for i in range(len(report) - 1)]

    increase = all((diff >= 1) and (diff <= 3) for diff in difference)
    decrease = all((diff >= -3) and (diff <= -1) for diff in difference)
    
    return increase or decrease
    

if __name__ == '__main__':

    reports = """
            7 6 4 2 1
            1 2 7 8 9
            9 7 6 2 1
            1 3 2 4 5
            8 6 4 4 1
            1 3 6 7 9
            """
    
    report_safety = []
    for report in reports.strip().splitlines():
        repo = list(map(int, report.split()))
        report_safety.append(is_safe(repo))
    print(f'How many reports are safe? {sum(report_safety)}')
        
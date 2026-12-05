
def maximum_meetings(start, end):

    meetings = []

    for i in range(len(start)):
        meetings.append((start[i], end[i], i + 1))

    # Sort meetings by ending time
    meetings.sort(key=lambda x: x[1])

    selected = []
    last_end_time = 0

    for meeting in meetings:
        start_time, end_time, meeting_number = meeting

        if start_time > last_end_time:
            selected.append(meeting_number)
            last_end_time = end_time

    return selected


start = [1, 3, 0, 5, 8, 5]
end = [2, 4, 6, 7, 9, 9]

result = maximum_meetings(start, end)

print("Selected Meetings:", result)
print("Maximum Meetings:", len(result))

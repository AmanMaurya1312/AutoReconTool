def save_output(data):

    with open("report.txt", "a") as f:
        f.write(data + "\n")

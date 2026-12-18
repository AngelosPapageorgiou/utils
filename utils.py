import os

def summarize(path):
    counts = {}
    for folder, subfolder, files in os.walk(path):
        for f in files:
            ext = os.path.splitext(f)[1]
            if ext in counts:
                counts[ext] +=1
            else:
                counts[ext] = 1
    return counts

def find_path(path, extensions = None):
    if extensions is None:
        types = summarize(path)
        extensions = list(types.keys())
    folders = {}
    for ext in extensions:
        folders[ext] = []

    for folder, subfolder, files in os.walk(path):
        for f in files:
            ext = os.path.splitext(f)[1]
            if ext in folders and folder not in folders[ext]:
                folders[ext].append(folder)

    result = {}
    for ext in extensions:
        if len(folders[ext]) == 0:
            print("Files not found", ext)
        else:
            result[ext] = os.path.commonpath(folders[ext])
    data_path = os.path.commonpath(list(result.values()))
    return data_path,result
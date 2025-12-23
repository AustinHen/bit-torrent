import bencoding 
import os
import hashlib

def generate_metainfo(file_path, piece_length, announce):
    ret = {'announce' : announce, 'info': {}}
    ret['info']['name'] =os.path.basename(file_path)
    ret['info']['piece length'] = piece_length
    #prob a good idea to to the hashing as we read in the files so we dont store them all in memory but oh well, im lazy
    to_hash = b""
    files_list = []

    if os.path.isfile(file_path):
        with open(file_path) as file:
            to_hash = file.read().encode()
            files_list = [{"length": len(to_hash), "path": file_path}]

    for root, dirs, files in os.walk(file_path):
        #a lets do sub dirs
        for file in files:
            print(file)
            with open("{}/{}".format(root, file)) as f:
                content = f.read().encode()
                to_hash += content

                path = root.split("/")
                path.append(file)
                files_list.append({"length": len(content), "path": path})

    if len(files_list) == 1:
        ret['info']['length'] = files_list[0]["length"]
    else:
        ret['info']['files'] = files_list

    to_hash = [to_hash[i:i+piece_length] for i in range(0, len(to_hash), piece_length)]
    ret['info']['pieces'] = list(map(lambda x: hashlib.sha1(x).hexdigest(), to_hash))

    print(ret)
    return bencoding.to_bencode(ret)

#generate_metainfo(".", 10, "meep")
print(generate_metainfo("meep.txt", 10, "meep"))

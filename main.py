from PIL import Image
import json

def rgb2hex(r,g,b):
    return "#{:02x}{:02x}{:02x}".format(r,g,b)

def give(a):
    arr=['.',',',':',';','+','*','?','%','S','#','@']
    return arr[a//25]

image=Image.open('pic.png')
a,b=image.size
pix=image.load()
colour=[]
chars=[]
for x in range(a):
    for y in range(b):
        z=pix[x,y]
        colour.append(rgb2hex(z[0],z[1],z[2]))
        chars.append(give(z[3]))
data={'size':[a,b],'colour':colour,'chars':chars}
with open("data.json", "w") as f:
    json.dump(data, f, indent=4)

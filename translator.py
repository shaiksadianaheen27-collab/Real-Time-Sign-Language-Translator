labels = {

0:"Hello",

1:"Yes",

2:"No",

3:"Thank You",

4:"I Love You"

}

def translate(index):

    return labels.get(index,"Unknown")
import cv2


def showImage(img):

    img = cv2.imread(img)
    if img is None:
        print("Image not found!")
        return None
    
    cv2.imshow("Image Viewer", img)
    return img

def saveImage(img):
    cv2.imwrite("Saved_image.jpg",img)
    print("Image saved successfully!")

while True:
    print("\n" + "-" * 50)
    print("1. View Image")
    print("2. Exit")
    print("-" * 50)
  
    choose = int(input("Choose options: "))
    match choose:
        case 1:
            img = input("Enter image path: ")
            img = showImage(img)
            
            if img is not None:
                cv2.waitKey(0)
                cv2.destroyAllWindows()

                save = input(
                    "Do you want to save a copy? (y/n): "
                )

                if save.lower() == "y":
                    saveImage(img)
        
        case 2:
            print("Goodbye!")
            break

        case _:
            print("Invalid option!")
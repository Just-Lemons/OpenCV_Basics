import cv2

img = cv2.imread("/home/justlemons/Downloads/lemon.jpg")

print("Dimensions of the image : ",img.shape)

width = img.shape[1]
height = 500
dim = (width,height)
resized = cv2.resize(img,dim)
# cv2.imwrite('black.jpg',img)

# cv2.imshow("window",img)
cv2.imshow("window",resized)

print("Dimensions of the image(resized) : ",img.shape)

cv2.waitKey(1000)

cv2.destroyAllWindows()
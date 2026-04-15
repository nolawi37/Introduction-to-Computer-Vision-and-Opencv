import cv2 
image=cv2.imread("example.jpg")

cv2.namedWindow("Loded image",cv2.WINDOW_NORMAL)
cv2.resizeWindow("Loded image",800,500)
cv2.imshow("Loded image",image)
cv2.waitKey(0)
cv2.destroyAllWindows()
print(f"image dimensions:{image.shape}")

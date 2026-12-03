import SimpleITK as sitk, numpy as np
a=np.zeros((20,20,20),np.float32); a[5:15,5:15,5:15]=100
img=sitk.GetImageFromArray(a); img.SetSpacing((1,1,2))
s=sitk.LabelShapeStatisticsImageFilter(); s.Execute(sitk.Cast(img>50,sitk.sitkUInt8)); print(s.GetPhysicalSize(1))

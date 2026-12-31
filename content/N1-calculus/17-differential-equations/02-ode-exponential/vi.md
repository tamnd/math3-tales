---
title: Đống càng to, tan càng nhanh
form: 2
quote: "Nhớ mang theo ghế. Bàn thì để hôm khác."
by: "Dòng ghi thêm dưới tờ giấy mời, nét chữ của Alice"
---

Trên tờ giấy mời đã có chỗ, có giờ, có cả bánh ngọt, chỉ thiếu ngày. Chỗ hẹn là khoảng đất trũng sau nhà giặt, nơi có một cái bàn đá. Lúc này chưa ai thấy cái bàn, vì một đống tuyết đang nằm đè lên. Đống tuyết nặng chừng 1000 tấn, và tuyết chưa tan thì chưa có buổi dã ngoại nào.

Một đống tuyết như thế nằm được bao lâu? Giáo sư Abel không đem tuyết ra cân. Ông hứng một cái xô dưới dòng nước nhỏ chảy ra ở chân đống. Nước chảy đi bao nhiêu thì vừa có bấy nhiêu tuyết tan, nên dòng nước cho biết đống tuyết đang nhỏ đi nhanh chừng nào. Chỗ trũng ấy khuất nắng, và tháng này ngày nào cũng ấm như nhau.

| Tuyết trong đống (tấn) | Dòng nước mang đi, tính bằng tấn mỗi ngày |
|---:|---:|
| 1000 | 100 |
| 800 | 80 |
| 500 | 50 |

Đống to mất nhiều, đống nhỏ mất ít. Ở chỗ trũng này, lúc nào mức hao mỗi ngày cũng bằng một phần mười chỗ tuyết đang có. Phép đo cho biết như thế, và ta lấy đó làm chỉ dẫn. Alice theo dõi suốt một tuần, và đến cuối tuần thì một nửa đã tan. Cô liền điền ngày vào giấy mời. Một tuần tan một nửa thì hai tuần tan hết, cô nhẩm như vậy, rồi viết: ngày 14.

![Hình 1. Kế hoạch của Alice: một đường thẳng từ ngày 0 qua ngày 7 xuống đến đất. Đống tuyết thì đi theo đường cong.](figs/01-vi.svg)

Đến ngày 14, họ ngồi ăn bánh trên một đống tuyết 247 tấn. Cái bàn ở đâu đó phía dưới. Bác Lummane cũng đến và đứng mà ăn. Tấm lưới ở bồn nước giờ đã gần mũi ủng của bác đến mức không ai đo nổi, và bác bảo chuyện này bác đoán trước rồi. Tuần đầu đống tuyết mất 503 tấn, nhưng tuần thứ hai chỉ mất 250, vì lúc ấy đống tuyết đã nhỏ hơn.

## Từ chỉ dẫn đến đường cong

Gọi $t$ là thời gian tính bằng ngày, $y$ là lượng tuyết tính bằng tấn. Bảng trên nói rằng

$$y'=-\frac{y}{10}.$$

Có dấu trừ vì tuyết mỗi lúc một ít. Đây là một phương trình vi phân như ở truyện 17.1. Từ nay ta cũng gọi phương trình như thế là một **chỉ dẫn**. Ta tìm đường cong xuất phát từ 1000. Mỗi ngày mất một phần mười, vậy sau một ngày có phải còn 900 không?

Gần đúng, nhưng hơi thấp. Dòng nước chỉ mang đi 100 tấn mỗi ngày ở đúng lúc đầu tiên. Đến trưa đống tuyết đã nhỏ hơn và dòng nước cũng yếu hơn. Nếu đến trưa tính lại, mỗi nửa ngày trừ đi một phần hai mươi, thì được $1000\cdot0{,}95\cdot0{,}95=902{,}5$. Nếu tính lại từng giờ thì được nhiều hơn một chút nữa.

| Ngày đầu tính mấy lần | Tuyết còn lại sau một ngày |
|---|---:|
| Một lần | 900,0 |
| Hai lần | 902,5 |
| Tính lại từng giờ | 904,6 |
| Tính lại từng lúc một | 904,8 |

Dòng cuối lấy từ một hàm số ta đã biết. Độ dốc của $e^x$ là $e^x$. Thay $x$ bằng $-\frac{t}{10}$ thì quy tắc đạo hàm của hàm hợp thêm vào thừa số $-\frac1{10}$, cho nên

$$y=1000\,e^{-t/10}$$

lúc nào cũng có độ dốc $-\frac{y}{10}$. Hàm này xuất phát từ 1000, và sau một ngày còn khoảng 904,8. Sau 7 và 14 ngày, công thức cho 496,6 và 246,6, đúng như ở chỗ trũng.

![Hình 2. Nửa sau của ngày đầu tiên, phóng to, nên trục bắt đầu từ 900. Tính một lần thì đường đi thẳng xuống 900. Tính lại lúc trưa thì đường gãy ở đó. Đường cong được tính lại từng lúc một.](figs/02-vi.svg)

## Biết đâu còn đường khác?

Ta đã có một đường cong xuất phát từ 1000 và biết nghe lời. Nhưng để ghi giấy mời thì thế chưa đủ. Biết đâu còn đường thứ hai cũng xuất phát từ 1000, cũng nghe lời, và tuyết lại đi theo đường ấy. Ở truyện 17.1 ta đã tạm tin là không có. Bây giờ ta chứng minh được.

Ta đặt cạnh đống tuyết một cái cốc có nước dâng lên. Lúc đầu cốc chứa 1 lít, và lúc nào mức tăng mỗi ngày cũng bằng một phần mười chỗ nước đang có. Tuyết giảm theo kiểu nào thì nước trong cốc tăng theo đúng kiểu ấy, nên ta biết lượng nước: $e^{t/10}$ lít. Một bên giảm theo tỉ lệ nào thì bên kia tăng theo đúng tỉ lệ ấy. Vậy nếu nhân hai bên với nhau, có thể hai thay đổi sẽ bù cho nhau. Cứ mỗi tuần ta thử một lần.

| Ngày | Tuyết (tấn) | Cốc nước (lít) | Tuyết nhân cốc nước |
|---:|---:|---:|---:|
| 0 | 1000 | 1 | 1000 |
| 7 | 496,6 | 2,014 | 1000 |
| 14 | 246,6 | 4,055 | 1000 |
| 21 | 122,5 | 8,166 | 1000 |

Số tấn tuyết và số lít nước đã làm tròn, còn tích thì đúng bằng 1000, và muốn thấy điều đó không cần công thức nào cho tuyết. Gọi $y$ là một đường bất kỳ biết nghe lời, dù ta đã biết hay chưa, và gọi $w$ là lượng nước trong cốc, với $w'=\frac{w}{10}$. Quy tắc đạo hàm của tích cho độ dốc của tích:

$$(yw)'=y'w+yw'=-\frac{yw}{10}+\frac{yw}{10}=0.$$

Tuyết lấy đi của tích bao nhiêu thì cốc nước trả lại bấy nhiêu, ở từng lúc một. Đại lượng có độ dốc 0 thì không thay đổi (Chương 8). Lúc đầu tích là $1000\cdot1$, vậy lúc nào cũng là 1000, và lượng tuyết buộc phải bằng 1000 chia cho lượng nước trong cốc. Đó chính là đường cong của ta. Ta không hề hỏi $y$ là đường nào, nên mọi đường xuất phát từ 1000 và biết nghe lời đều là đường này.

![Hình 3. Tuyết giảm, nước trong cốc tăng, còn tích của chúng không đổi.](figs/03-vi.svg)

::: {.verse}
**Đống tuyết và cốc nước**

| Tuyết rằng: "Tôi lớn hao nhiều,
| Càng vơi càng chậm, sớm chiều tan lâu."
| Cốc rằng: "Tôi chậm lúc đầu,
| Càng đầy càng gấp, về sau dâng trào."
| Tuyết rằng: "Chẳng có cân nào
| Cân tôi cho nổi, biết sao mà lần."
| Cốc rằng: "Nào có cần cân,
| Lấy nghìn chia nước, ra phần tuyết đây."
:::

## Cứ bảy ngày lại vơi một nửa

Bao giờ thì một nửa đống tuyết tan hết? Ta phải giải $e^{-t/10}=\frac12$. Logarit tự nhiên ở Chương 11 làm ngược lại phép lũy thừa của $e$, và cho

$$t=10\ln2\approx6{,}93.$$

Con số 1000 đã biến mất khỏi phép tính. Một đống 40 tấn nằm ở chỗ trũng ấy cũng cần 6,93 ngày để tan nửa đầu. Qua những ngày đó, phần còn lại cũng là một đống tuyết như bao đống khác, nên lại cần 6,93 ngày để tan một nửa. Khoảng thời gian này gọi là **chu kỳ bán rã**, nghĩa là thời gian để còn lại một nửa. Bác Lummane mỗi ngày đi một nửa quãng đường còn lại cũng theo đúng đường cong ấy, với chu kỳ bán rã là một ngày.

![Hình 4. Cứ 6,93 ngày tuyết lại còn một nửa, dù trước đó có bao nhiêu.](figs/04-vi.svg)

Vậy ngày nào chỗ trũng sạch tuyết? Đường cong không cho ngày nào cả, vì $1000e^{-t/10}$ không bao giờ bằng 0. Nhưng đường cong cho biết bao giờ còn dưới 10 tấn: sau $10\ln100\approx46$ ngày. Đến lúc ấy thì cũng không nên tin đường cong nữa. Chỉ dẫn được đo trên những đống tuyết lớn, vào những ngày lặng gió. Một mảng tuyết mỏng cuối cùng trên bàn đá còn tùy vào nắng, vào gió, và tan theo cách riêng. Giấy mời mới ghi ngày 50, kèm lời dặn mang theo một cái xẻng.

## Trà nguội về hai mươi độ

Sau buổi dã ngoại ai cũng lạnh, may mà trong nhà giặt có trà. Trong phòng 20 độ, trà 90 độ. Năm phút sau, trà còn 80 độ. Oliver thích uống trà ở 50 độ. Năm phút nguội đi 10 độ, vậy tính từ lúc rót, đủ hai mươi phút là vừa.

Trà có theo cùng một chỉ dẫn với tuyết không? Nhiệt độ của trà thì không: để trong phòng ấm, trà không thể nguội xuống 0 độ. Cái giảm dần là **độ chênh** giữa trà và phòng. Lúc đầu độ chênh là 70 độ, sau năm phút là 60. Chỉ dẫn nói rằng độ chênh lúc nào cũng mất đi cùng một tỉ lệ của chính mình, nên cứ năm phút lại được nhân với $\frac67$.

| Phút | Oliver tính | Độ chênh | Trà |
|---:|---:|---:|---:|
| 0 | 90 | 70 | 90 |
| 5 | 80 | 60 | 80 |
| 10 | 70 | 51,4 | 71,4 |
| 15 | 60 | 44,1 | 64,1 |
| 20 | 50 | 37,8 | 57,8 |

![Hình 5. Trà nguội dần về nhiệt độ phòng, không phải về 0 độ. Sau khoảng 27,5 phút trà đi qua mức 50 độ.](figs/05-vi.svg)

Sau hai mươi phút trà vẫn còn quá nóng, nên Oliver ngồi xuống tìm cho ra đúng lúc. Sau $n$ lần năm phút, độ chênh là $70\cdot\left(\frac67\right)^n$, và phải còn 30 độ. Vậy $\left(\frac67\right)^n=\frac37$. Logarit đưa $n$ từ số mũ xuống: $n\ln\frac67=\ln\frac37$, tức là $-0{,}154\,n=-0{,}847$, nên $n\approx5{,}5$. Đó là 27,5 phút. Đang lúc đắc ý, cậu ngẩng lên thì đã qua 40 phút, và trà còn 40 độ.

Độ chênh giảm như thế lại là một chỉ dẫn lấy từ phép đo. Với một tách trà trong phòng lặng gió thì khá khớp, còn có người thổi vào thì hỏng.

## Chiếc đồng hồ trong thớ gỗ

Hôm ngày 14, ở mép đống tuyết ló ra một thân cây đen. Bác Lummane mang về một mảnh dăm. Khi còn sống, cây lấy cacbon từ không khí, và một phần rất nhỏ trong đó là loại sẽ phân rã, gọi là cacbon-14. Cây chết rồi thì không có gì thêm vào nữa, chỗ đang có giảm dần theo chỉ dẫn của tuyết, nhưng chu kỳ bán rã là khoảng 5730 năm.

Mảnh dăm chỉ còn 30 phần trăm lượng cacbon-14 của gỗ tươi. Số ấy bé hơn một nửa và lớn hơn một phần tư, vậy đã qua hơn một mà chưa đến hai chu kỳ bán rã. Ở đây $\left(\frac12\right)^n=0{,}3$, nên $n=\frac{\ln0{,}3}{\ln0{,}5}\approx1{,}74$ chu kỳ bán rã, tức là 9950 năm. Phép tính này tin rằng không khí thời ấy có nhiều cacbon-14 như bây giờ. Điều đó không hẳn đúng, và các phòng thí nghiệm hiệu chỉnh nhờ những cây già mà ta đếm được vòng gỗ.

## Con đường đã đi

![Hình 6. Từ một chỉ dẫn đến ba công dụng. Cốc nước ở giữa cho thấy không còn đường cong nào khác.](figs/06-vi.svg)

Sau chỗ trũng, bên kia sống núi, có một đống tuyết nữa cũng to như thế, nhưng nằm ở sườn phía nam. Nắng ở đó mỗi ngày một gắt, nên đến ngày 20 tuyết không còn tan theo tỉ lệ của ngày đầu. Biết làm gì với một chỉ dẫn có cả tuyết lẫn ngày tháng?

## Bí mật toán học

> **Định lý.** Cho số thực $k$. Các nghiệm của $y'=ky$ trên một khoảng là các hàm số $y=Ce^{kx}$ với hằng số $C$, ngoài ra không còn nghiệm nào khác. Với giá trị ban đầu $y(x_0)=y_0$, có đúng một nghiệm:
> $$y=y_0\,e^{k(x-x_0)}.$$
>
> **Chu kỳ bán rã và thời gian tăng gấp đôi.** Nếu $k<0$, cứ sau mỗi khoảng $\frac{\ln2}{|k|}$ đại lượng còn một nửa. Nếu $k>0$, cứ sau mỗi khoảng $\frac{\ln2}{k}$ đại lượng tăng gấp đôi. Cả hai khoảng này không phụ thuộc vào độ lớn của đại lượng.

Cách đọc các ký hiệu: $k$ là tỉ lệ mà $y$ thay đổi trong một đơn vị thời gian, với tuyết là $-\frac1{10}$ mỗi ngày. $|k|$ là giá trị tuyệt đối của $k$. Hằng số $C$ là giá trị tại $x=0$. Nếu khoảng đang xét không chứa 0 thì ta dùng $x_0$ và $y_0$.

*Chứng minh.* Quy tắc đạo hàm của hàm hợp cho thấy $Ce^{kx}$ là nghiệm. Bây giờ cho $y$ là một nghiệm bất kỳ và đặt $g=ye^{-kx}$. Khi đó $g'=(y'-ky)e^{-kx}=0$, nên $g$ bằng một hằng số $C$ trên khoảng ấy, tức là $y=Ce^{kx}$. Giá trị ban đầu cho $C=y_0e^{-kx_0}$.

Chỗ còn thiếu ở truyện 17.1 nay đã đủ: ở đó khoảng cách đến cây gậy thỏa mãn $g'=g$, vậy khoảng cách ấy là $Ce^x$. Với một mức $R$ không đổi, chẳng hạn nhiệt độ phòng, phương trình là $y'=-k(y-R)$. Độ chênh $u=y-R$ có đạo hàm $u'=y'=-ku$, nên $y=R+Ce^{-kt}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $y'=ky$ | Tuyết mỗi ngày hao một phần mười của chính mình | Những thứ thay đổi theo độ lớn của mình |
| Độ dốc thuộc về từng lúc | 904,8 chứ không phải 900 | Khỏi lẫn tốc độ với lượng mất trong cả ngày |
| Cốc nước dâng | Tuyết nhân cốc nước luôn là 1000 | Chứng minh không còn nghiệm nào khác |
| Chu kỳ bán rã | 6,93 ngày cho mỗi nửa | Tính mà không cần biết có bao nhiêu |
| Độ chênh so với một mức | Tách trà trong phòng 20 độ | Nguội đi và ấm lên |
| Mô hình có giới hạn | Mảng tuyết cuối cùng trên bàn đá | Biết lúc nào thôi tin đường cong |

## Thử nghĩ xem

1. Gửi 1 euro với lãi 5 phần trăm một năm, trong 10 năm. Được bao nhiêu nếu lãi nhập vào vốn mỗi năm một lần, mỗi tháng một lần, hoặc từng lúc một? Trong trường hợp cuối, bao nhiêu năm thì tiền tăng gấp đôi?
2. Một nghiệm của $y'=-3y$ có giá trị 2 tại $x=1$. Hãy tìm nghiệm ấy. Tại $x=0$ nghiệm có giá trị bao nhiêu?
3. Hai đống tuyết 1000 tấn và 400 tấn nằm ở cùng chỗ trũng. Có lúc nào đống nhỏ đúng bằng nửa đống lớn không? Còn hiệu của hai đống thì có giảm không?

::: {.answers}
**Lời giải.** 1. Mỗi năm một lần cho $1{,}05^{10}\approx1{,}62889$, mỗi tháng một lần cho $(1+\frac{0{,}05}{12})^{120}\approx1{,}64701$. Từng lúc một nghĩa là $y'=0{,}05y$, và kết quả là $e^{0{,}5}\approx1{,}64872$. Tiền tăng gấp đôi sau $\frac{\ln2}{0{,}05}\approx13{,}9$ năm. 2. Đó là $y=2e^{-3(x-1)}$, và tại 0 giá trị là $2e^3\approx40{,}2$. 3. Không. Cả hai cùng nhân với $e^{-t/10}$, nên đống nhỏ luôn bằng 0,4 đống lớn. Hiệu là $600e^{-t/10}$. Hiệu cũng theo phương trình ấy và cứ 6,93 ngày lại còn một nửa.
:::

## Ghi chú lịch sử

**Thử trên những vật đã biết tuổi.** Năm 1960, Willard Libby nhận giải Nobel Hóa học cho phương pháp dùng cacbon-14 để xác định tuổi. Bài diễn văn ở lễ trao giải kể ông đã thử phương pháp ấy ra sao. Nhóm của ông lấy than và gỗ trong những ngôi mộ Ai Cập đã biết niên đại từ nguồn khác, có ngôi khoảng 5000 năm tuổi, có ngôi khoảng 2000 năm. Họ còn lấy lõi gỗ của cây hồng sam và linh sam Douglas, những cây có thể đếm được vòng gỗ. Chu kỳ bán rã nêu trong diễn văn là 5600 năm: sau từng ấy năm còn một nửa, thêm 5600 năm nữa thì còn một phần tư. Con số 5730 năm trong truyện là của những phép đo về sau.

*Nguồn: Diễn văn trao giải Nobel Hóa học năm 1960, nobelprize.org.*

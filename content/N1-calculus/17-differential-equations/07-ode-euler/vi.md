---
title: Đi một bước, rồi nhìn lại
form: 2
quote: "Đáp số đầu tiên tốn của tôi hai xentimét bút chì. Mà cũng sai chừng ấy."
by: "Alice, với mẩu bút chì rất ngắn"
---

Muốn có con số thì lấy bút chì mà tính. Bí quyết chỉ có thế, và cây bút chì của Alice đã cụt mất một nửa. Trời đã tối, trên bàn là chỉ dẫn của giáo sư cho cái hồ. Người ta báo rằng nửa đêm sẽ có gió ấm. Từ lúc ấy, mỗi giờ tuyết lại tan nhiều hơn và đổ vào hồ, còn nước hồ càng cao thì càng chảy đi nhiều ở cửa hồ.

Gọi $y$ là độ cao của mặt hồ, tính bằng mét kể từ mực nước lúc nửa đêm, và $t$ là số giờ sau nửa đêm. Chỉ dẫn là

$$y'=\frac{t-y^2}{20},\qquad y(0)=0.$$

Nếu hồ dâng 1,5 mét thì nước tràn qua bậc cửa nhà giặt, rồi theo con đường nhỏ chảy xuống làng. Trên đường ấy có một cánh cổng. Dân làng muốn biết mấy giờ thì phải đóng cổng. Họ không hỏi công thức. Họ hỏi mấy giờ, và ngay trong đêm bác Lummane sẽ mang câu trả lời xuống.

Không có công thức nào làm từ các hàm số trong cuốn sách này giải được chỉ dẫn ấy. Điều này ta tạm tin mà không chứng minh. Nhưng chính chỉ dẫn thì vẫn có đó. Ở mỗi lúc và mỗi độ cao, chỉ dẫn cho biết độ dốc, như những nút bấc trong bồn đá ở truyện 17.1.

## Đi thẳng hai giờ liền

Thế là cô bé Alice làm như khi cầm một tấm bản đồ đầy mũi tên. Cô bắt đầu từ chỗ xuất phát, đọc độ dốc ở đó, rồi cứ theo hướng ấy đi thẳng hai giờ. Sau đó cô dừng lại và đọc độ dốc ở chỗ mới.

| Giờ $t$ | Độ cao $y$ | Độ dốc $\frac{t-y^2}{20}$ | Tăng trong hai giờ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 2 | 0 | 0,1 | 0,2 |
| 4 | 0,2 | 0,198 | 0,4 |
| 6 | 0,6 | 0,282 | 0,56 |
| 8 | 1,16 | 0,333 | 0,67 |
| 10 | 1,83 | | |

Đó là **phương pháp Euler**: giá trị mới = giá trị cũ + bước nhân độ dốc. Không cần ý tưởng gì, chỉ cần kiên nhẫn. Giữa giờ thứ 8 và giờ thứ 10 hồ vượt mức 1,5 mét, và nếu nối hai điểm bằng một đoạn thẳng thì đó là lúc 9 giờ 1 phút. Bác Lummane đã xỏ xong một chiếc giày.

Oliver nhìn vào dòng đầu. Theo dòng ấy thì từ nửa đêm đến hai giờ hồ không nhúc nhích chút nào. Mà tuyết đã tan suốt hai giờ rồi! Lúc nửa đêm độ dốc bằng 0, và Alice đã tin số 0 ấy suốt hai giờ liền. Dòng nào cũng vậy. Độ dốc tăng lên trong mỗi bước, còn cô thì lấy độ dốc ở đầu bước. Vì thế đường của cô đi sau mặt hồ, mà báo động muộn thì tệ hơn báo động sớm.

![Hình 1. Đường gấp khúc của Alice với bước hai giờ, và cái hồ. Mỗi đoạn giữ nguyên độ dốc ở đầu đoạn, nên cả đường bị tụt lại.](figs/01-vi.svg)

## Bước ngắn đi một nửa

Cách chữa thì đơn giản. Phải nhìn lại thường xuyên hơn. Với bước một giờ, bậc cửa ngập lúc 8 giờ 37 phút, với bước nửa giờ là 8 giờ 26 phút, với bước mười lăm phút là 8 giờ 21 phút. Lần này phải viết 34 dòng, và cây bút chì chỉ còn kẹp được giữa hai móng tay. Còn phải làm thế đến bao giờ?

Về sau giáo sư cho máy tính với bước vài giây, nhờ thế ta biết hồ thật sự ra sao. Lúc tám giờ hồ cao 1,423 mét, và nước đến bậc cửa lúc tám giờ mười lăm. Trong bảng, ta so các độ cao vào lúc tám giờ.

| Bước | Số dòng đến tám giờ | Độ cao lúc tám giờ (m) | Thấp hơn hồ |
|---:|---:|---:|---:|
| 2 giờ | 4 | 1,160 | 26,3 cm |
| 1 giờ | 8 | 1,305 | 11,9 cm |
| 30 phút | 16 | 1,367 | 5,6 cm |
| 15 phút | 32 | 1,396 | 2,7 cm |

![Hình 2. Bước 2 giờ, 1 giờ và nửa giờ. Mỗi lần chia đôi bước, đường gấp khúc rút ngắn chừng một nửa khoảng cách đến mặt hồ.](figs/02-vi.svg)

Bảng này như muốn nói: bước còn một nửa thì sai số còn một nửa. Điều đó có lý do. Trong một bước, đường cong uốn khỏi đoạn thẳng, và theo công thức ở Chương 9 thì mất khoảng $\frac{h^2}2y''$, với $h$ là độ dài bước. Bước còn một nửa thì mỗi bước chỉ mất một phần tư. Nhưng số bước lại gấp đôi, mà hai lần một phần tư là một nửa. Sai số của bước trước được các bước sau mang theo, và sợi dây ở truyện 17.6 giữ cho sai số ấy không lớn lên vô hạn.

Có người tưởng rằng sai số nào cũng nhỏ thì chẳng hại gì. Tưởng thế là nhầm. Phải xem chúng nhỏ đến đâu và có bao nhiêu cái. Nếu bước còn một nửa mà sai số của mỗi bước cũng chỉ còn một nửa thì chẳng được lợi gì.

Bảng này còn dùng được vào một việc nữa. Từ dòng thứ ba đến dòng cuối, độ cao đã nhích 2,9 xentimét, và vẫn còn thiếu 2,7. Vậy lần chia đôi cuối cùng cho biết đại khái còn thiếu bao nhiêu. Muốn thấy điều đó thì không cần biết mặt hồ thật. Đây chỉ là kinh nghiệm chứ không phải chứng minh, nhưng nhờ vậy mà ngay trong đêm Alice biết rằng 8 giờ 21 vẫn còn muộn chừng năm phút.

::: {.verse}
**Người đưa tin**

| Đi xong một nửa đường dài,
| Còn bao nhiêu nữa, chia hai lại vừa.
| Người ta đang ngủ, hay chưa?
| Đèn chong một ngọn, gió đưa lập lòe.
| Cổng làng chẳng tới, ai dè
| Đủ gần thì họ vẫn nghe tiếng mình.
| Dừng chân giữa chốn lặng thinh,
| Tù và một tiếng, rung rinh cả làng.
:::

## Nhìn cả hai đầu bước

Chia đôi thêm năm lần nữa thì hết bút chì. Đúng lúc ấy Oliver nảy ra một ý, vì cậu vẫn còn bực với dòng đầu tiên. Lúc nửa đêm độ dốc là 0, lúc hai giờ là 0,1. Cả hai số đều không đúng cho trọn bước. Vậy sao không lấy trung bình?

Có một chỗ khó. Muốn có độ dốc ở cuối bước thì cần độ cao ở cuối bước, mà đó chính là thứ đang phải tìm. Vậy trước hết ta đi thử một bước Euler, đọc độ dốc ở đó, quay lại, rồi mới đi bước thật với trung bình của hai độ dốc. Với hai giờ đầu tiên, cách này cho $2\cdot0{,}05=0{,}1$ mét. Hồ cũng đã dâng 0,1 mét.

![Hình 3. Một bước, hai lần nhìn. Bước thử cho biết độ dốc ở đầu bên kia, còn bước thật thì lấy trung bình.](figs/03-vi.svg)

Đó là **phương pháp Heun**. Đây chính là quy tắc hình thang của Chương 13, đem dùng cho một đường cong mà ta còn chưa biết. Chỉ với bốn bước, mỗi bước hai giờ, phương pháp này cho 1,424 mét vào lúc tám giờ, và sai một milimét. Để xem sai số nhỏ đi thế nào, ta lấy một chỉ dẫn đã biết nghiệm, $y'=y$ xuất phát từ 1, và nhìn vào thời điểm 1.

| Số bước | Sai số của Euler | Sai số của Heun |
|---:|---:|---:|
| 10 | 0,1245 | 0,0042 |
| 20 | 0,0650 | 0,00109 |
| 40 | 0,0332 | 0,00028 |

Với Euler, bước còn một nửa thì sai số còn một nửa, với Heun thì còn khoảng một phần tư. Về con số một phần tư, ở đây ta chỉ có bảng này, và bảng không chứng minh được gì cho những chỉ dẫn khác. Với mọi chỉ dẫn đủ trơn thì điều đó cũng đúng, nhưng ở đây ta tạm tin mà không chứng minh.

![Hình 4. Chỉ dẫn y' = y xuất phát từ 1. Bước 0,5, 0,25 và 0,1 đi đến 5,06, 5,96 và 6,73. Nghiệm đạt đến 7,39.](figs/04-vi.svg)

## Khi bước quá dài

Bước quá dài có thể gây ra chuyện tệ hơn là đến muộn. Một giọt trà rơi xuống giấy, ấm hơn căn phòng 10 độ, và một giọt như thế nguội rất nhanh. Giả sử chỉ dẫn của giọt trà là $y'=-20y$, thời gian tính bằng giờ. Oliver đi những bước dài một phần tám giờ, vì cậu thấy bảy phút rưỡi đâu có dài. Mỗi bước nhân với $1-20\cdot\frac18=-1{,}5$. Thế là giọt trà có 10 độ, −15, 22,5, −33,8 rồi 50,6, và hết một giờ thì nóng hơn căn phòng 256 độ. Thật ra lúc đó giọt trà đã nguội như tờ giấy.

![Hình 5. Giọt trà. Bước quá dài thì các số nhảy từ bên này sang bên kia và lớn dần. Đường cong thật thì đi về 0.](figs/05-vi.svg)

Sức kéo về 0 rất mạnh, và bước dài thì lần nào cũng vọt quá đà xa hơn. Thừa số $1-20h$ phải nằm giữa −1 và 1, nên bước $h$ phải ngắn hơn một phần mười giờ, tức là sáu phút. Những chỉ dẫn bắt ta phải đi bước ngắn như thế gọi là chỉ dẫn cứng, và có những phương pháp khác dành cho chúng.

Thời tiết ngày mai cũng được tính theo kiểu này: một chỉ dẫn, một chỗ xuất phát, đi một bước, rồi nhìn lại. Phương pháp thì tinh vi hơn và có đến hàng triệu con số, nhưng ở đó cũng chẳng ai có công thức.

## Con đường đã đi

![Hình 6. Từ một bước có hai con đường đi tiếp: bước ngắn hơn, hoặc độ dốc tốt hơn. Lời nhắc ở dưới cùng áp dụng cho cả hai.](figs/06-vi.svg)

Mười một giờ đêm, bác Lummane lên đường với mảnh giấy ghi "tám giờ mười lăm". Từ đây đến làng 12,8 kilômét, và mỗi giờ bác đi một nửa quãng còn lại. Đến năm giờ sáng vẫn còn thiếu 200 mét, và lúc nào cũng sẽ còn thiếu. Thế là bác rút trong áo khoác xám ra một chiếc tù và. Trên nhà giặt không ai nghe được tiếng gì, nhưng họ thấy đèn ở cổng làng sáng lên, ngọn này rồi đến ngọn khác. Tám giờ mười lăm, nước hồ chầm chậm tràn qua bậc cửa, và gặp ngay cái bồn đầy nút bấc vẫn còn nguyên nước. Bây giờ phải tháo cạn cái bồn ấy. Rút nút ở chỗ nào đây?

## Bí mật toán học

> **Phương pháp Euler.** Với $y'=f(x,y)$, $y(x_0)=y_0$ và bước $h>0$, đặt $x_k=x_0+kh$ và
> $$y_{k+1}=y_k+h\,f(x_k,y_k).$$
>
> **Định lý.** Cho $y$ là một nghiệm trên $[x_0,x_0+T]$ với $|y''|\le K$. Cho $f$ thỏa mãn điều kiện Lipschitz theo $y$ với hằng số $L>0$. Khi đó, với mọi $k$ thỏa mãn $kh\le T$,
> $$|y(x_k)-y_k|\le\frac{Kh}{2L}\left(e^{L(x_k-x_0)}-1\right).$$
>
> **Phương pháp Heun.** Với $s_1=f(x_k,y_k)$ và $s_2=f(x_k+h,\,y_k+hs_1)$, đặt $y_{k+1}=y_k+\frac h2(s_1+s_2)$.

Cách đọc các ký hiệu: $y(x_k)$ là giá trị thật tại $x_k$, còn $y_k$ là giá trị tính được. $K$ cho biết nghiệm uốn mạnh đến đâu, $L$ là độ căng của sợi dây. Cận này có thừa số $h$: bước còn một nửa thì cận còn một nửa. Điều kiện Lipschitz phải đúng cho mọi độ cao xuất hiện, cả giá trị thật lẫn giá trị tính được.

*Chứng minh.* Đặt $e_k=|y(x_k)-y_k|$. Theo công thức Taylor (Chương 9), $y(x_{k+1})=y(x_k)+h\,f(x_k,y(x_k))+r_k$ với $|r_k|\le\frac12Kh^2$. Ta trừ đi dòng của phương pháp Euler. Theo điều kiện Lipschitz,

$$e_{k+1}\le(1+hL)\,e_k+\tfrac12Kh^2.$$

Với $q=1+hL$ và $e_0=0$, từ đó suy ra $e_k\le\frac12Kh^2(1+q+\dots+q^{k-1})$. Tổng trong ngoặc là $\frac{q^k-1}{hL}$, và $q^k\le e^{hLk}=e^{L(x_k-x_0)}$.

Với cái hồ cho đến tám giờ, ta lấy được $K=0{,}05$ và $L=0{,}15$. Với $h=\frac14$, cận là khoảng 10 xentimét, còn sai số thật là 2,7. Cận là một lời hứa, và ở đây lời hứa khá dè dặt. Với giọt trà thì $L=20$, và thừa số $e^{20}$ làm cho lời hứa chẳng còn giá trị gì.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương pháp Euler | Đi thẳng, dừng, nhìn lại | Lấy con số từ một chỉ dẫn không có công thức |
| Cấp 1 | Sai số một phần tư, nhưng số bước gấp đôi | Biết chia đôi bước thì được lợi bao nhiêu |
| Lần chia đôi cuối cùng | Nhích 2,9 xentimét, còn thiếu 2,7 | Đoán sai số khi không biết nghiệm |
| Phương pháp Heun | Một bước thử, rồi lấy trung bình | Độ dốc tốt hơn thay cho bước ngắn hơn |
| Chỉ dẫn cứng | Giọt trà lúc nóng lúc lạnh | Xem lại bước trước khi tin con số |

## Thử nghĩ xem

1. Lấy $y'=x+y$ với $y(0)=1$ và đi hai bước Euler với $h=\frac12$. Nghiệm là $2e^x-x-1$. Sai số tại $x=1$ là bao nhiêu?
2. Đi một bước Heun cho $y'=y$ từ giá trị 1. So sánh với chuỗi của $e^h$.
3. Muốn sai số nhỏ đi mười lần thì bước phải ngắn đi bao nhiêu lần với Euler, và bao nhiêu lần với Heun?

::: {.answers}
**Lời giải.** 1. Sau bước đầu $y=1+\frac12\cdot1=1{,}5$, sau bước thứ hai $1{,}5+\frac12(0{,}5+1{,}5)=2{,}5$. Nghiệm có giá trị $2e-2\approx3{,}44$, vậy còn thiếu khoảng 0,94. 2. $s_1=1$ và $s_2=1+h$, nên bước này cho $1+h+\frac{h^2}2$. Đó là ba số hạng đầu của chuỗi, và sai số của một bước bắt đầu bằng $\frac{h^3}6$. 3. Khoảng mười lần với Euler. Với Heun thì khoảng $\sqrt{10}\approx3{,}2$ lần, vì ở đó sai số đi theo $h^2$.
:::

## Ghi chú lịch sử

**60 000 người cho thời tiết ngày mai.** Năm 1922, Lewis Fry Richardson xuất bản cuốn *Weather Prediction by Numerical Process*. Trong đó ông lấy các phương trình của không khí và giải từng bước bằng con số. Tất cả đều phải tính bằng tay. Ông tính ra rằng cần 60 000 người thì mới có thời tiết ngày mai trước khi ngày mai đến.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Lewis Fry Richardson", MacTutor History of Mathematics, Đại học St Andrews.*

**Tính lại bằng tay.** Năm 1962, John Glenn sắp bay quanh Trái Đất. Đường bay của khoang tàu đã được máy điện tử tính sẵn. Ông đề nghị các kỹ sư nhờ Katherine Johnson đưa đúng những con số ấy qua đúng những phương trình ấy bằng tay, trên chiếc máy tính để bàn của bà. Bà nhớ ông đã bảo rằng nếu bà nói các con số ổn thì ông sẵn sàng lên đường. Ông đã bay, và chuyến bay thành công.

*Nguồn: NASA, "Katherine Johnson Biography", nasa.gov.*

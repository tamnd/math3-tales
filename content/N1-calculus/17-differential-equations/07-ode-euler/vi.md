---
title: Đi một bước, rồi nhìn lại
form: 2
quote: "Đáp số đầu tiên tốn của tôi hai xentimét bút chì, mà lại muộn mất bốn mươi sáu phút."
by: "Alice, với mẩu bút chì rất ngắn"
---

Muốn có con số thì lấy bút chì mà tính. Bí quyết chỉ có thế, và cây bút chì của Alice đã cụt mất một nửa. Trời đã tối, trên bàn là chỉ dẫn của giáo sư cho cái hồ. Người ta báo rằng nửa đêm sẽ có gió ấm. Từ lúc ấy, mỗi giờ tuyết lại tan nhiều hơn và đổ vào hồ, còn nước hồ càng cao thì càng chảy đi nhiều ở cửa hồ.

Gọi $y$ là độ cao của mặt hồ, tính bằng mét kể từ mực nước lúc nửa đêm, và $t$ là số giờ sau nửa đêm. Chỉ dẫn là

$$y'=\frac{t-y^2}{20},\qquad y(0)=0.$$

Nếu hồ dâng 1,5 mét thì nước tràn qua bậc cửa nhà giặt, rồi theo con đường nhỏ chảy xuống làng. Trên đường ấy có một cánh cổng. Dân làng muốn biết mấy giờ thì phải đóng cổng. Họ không hỏi công thức. Họ hỏi mấy giờ, và ngay trong đêm bác Lummane sẽ mang câu trả lời xuống.

Nghiệm của chỉ dẫn ấy không viết được bằng các hàm số trong cuốn sách này. Điều này ta tạm tin mà không chứng minh. Nhưng chính chỉ dẫn thì vẫn có đó. Ở mỗi lúc và mỗi độ cao, chỉ dẫn cho biết độ dốc, như những nút bấc trong bồn đá ở truyện 17.1.

## Đi thẳng hai giờ liền

Thế là Alice coi chỉ dẫn như một tấm bản đồ đầy mũi tên. Cô bắt đầu từ chỗ xuất phát, đọc độ dốc ở đó, rồi cứ theo hướng ấy đi thẳng hai giờ. Sau đó cô dừng lại và đọc độ dốc ở chỗ mới.

| Giờ $t$ | Độ cao $y$ | Độ dốc $\frac{t-y^2}{20}$ | Tăng trong hai giờ |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 2 | 0 | 0,1 | 0,2 |
| 4 | 0,2 | 0,198 | 0,4 |
| 6 | 0,6 | 0,282 | 0,56 |
| 8 | 1,16 | 0,333 | 0,67 |
| 10 | 1,83 | | |

Đó là **phương pháp Euler**: giá trị mới = giá trị cũ + bước nhân độ dốc. Không cần ý tưởng gì, chỉ cần kiên nhẫn. Giữa giờ thứ 8 và giờ thứ 10 hồ vượt mức 1,5 mét, và nếu nối hai điểm bằng một đoạn thẳng thì đó là lúc 9 giờ 1 phút. Bác Lummane đã xỏ xong một chiếc ủng.

Oliver nhìn vào dòng đầu. Theo dòng ấy thì từ nửa đêm đến hai giờ hồ không nhúc nhích chút nào. Mà tuyết đã tan suốt hai giờ rồi! Lúc nửa đêm độ dốc bằng 0, và Alice đã tin số 0 ấy suốt hai giờ liền. Cho đến tám giờ, dòng nào cũng vậy: độ dốc tăng lên trong mỗi bước, còn cô thì lấy độ dốc ở đầu bước. Vì thế đường của cô luôn thấp hơn mặt hồ, mà báo động muộn thì tệ hơn báo động sớm.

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

![Hình 2. Bước 2 giờ, 1 giờ và nửa giờ, đều bắt đầu từ nửa đêm, vẽ từ bốn giờ trở đi. Mỗi lần chia đôi bước, đường gấp khúc rút ngắn chừng một nửa khoảng cách đến mặt hồ.](figs/02-vi.svg)

Bảng này như muốn nói: bước còn một nửa thì sai số còn một nửa. Nhìn vào lúc nửa đêm sẽ thấy lý do. Ở đó độ dốc bằng 0, nhưng cứ mỗi giờ tăng thêm 0,05, và đó là $y''$. Theo công thức ở Chương 9, đường cong rời một đoạn thẳng dài $h$ một khoảng chừng $\frac{h^2}2y''$. Với hai giờ thì đó là $\frac{2^2}2\cdot0{,}05=0{,}1$ mét, đúng bằng phần mà dòng đầu đã bỏ sót. Với một giờ thì là $\frac{1^2}2\cdot0{,}05=0{,}025$, chỉ còn một phần tư. Vậy bước còn một nửa thì mỗi bước chỉ mất một phần tư. Nhưng số bước lại gấp đôi, mà hai lần một phần tư là một nửa. Người ta nói phương pháp Euler có **cấp** 1, vì toàn bộ sai số tỉ lệ với lũy thừa bậc nhất của $h$.

Các bước sau mang theo sai số cũ và có thể làm sai số ấy lớn lên. Lớn lên bao nhiêu thì sợi dây ở truyện 17.6 cho biết. Với cái hồ, cho đến tám giờ, nhiều nhất là 3,3 lần.

Bảng này còn dùng được vào một việc nữa. Từ dòng thứ ba đến dòng cuối, độ cao đã nhích 2,9 xentimét, và vẫn còn thiếu 2,7. Vậy lần chia đôi cuối cùng cho biết đại khái còn thiếu bao nhiêu. Muốn thấy điều đó thì không cần biết mặt hồ thật. Đây chỉ là kinh nghiệm chứ không phải chứng minh, nhưng với đồng hồ cũng dùng được. Từ 8 giờ 26 đến 8 giờ 21, lần chia đôi cuối cùng lợi được năm phút, nên ngay trong đêm Alice biết rằng 8 giờ 21 vẫn còn muộn chừng năm phút.

::: {.verse}
**Người đưa tin**

| Đi xong một nửa đường dài,
| Còn bao nhiêu nữa, chia hai vẫn thừa.
| Người ta đang ngủ, hay chưa?
| Đèn chong một ngọn, gió đưa lập lòe.
| Cổng làng chẳng tới, ai dè
| Đủ gần thì họ vẫn nghe tiếng mình.
| Dừng chân giữa chốn lặng thinh,
| Tù và một tiếng, thình lình đèn lên.
:::

## Nhìn cả hai đầu bước

Chia đôi thêm năm lần nữa thì hết bút chì. Đúng lúc ấy Oliver nảy ra một ý, vì cậu vẫn còn bực với dòng đầu tiên. Lúc nửa đêm độ dốc là 0, lúc hai giờ là 0,1. Cả hai số đều không đúng cho trọn bước. Vậy sao không lấy trung bình?

Có một chỗ khó. Muốn có độ dốc ở cuối bước thì cần độ cao ở cuối bước, mà đó chính là thứ đang phải tìm. Vậy trước hết ta đi thử một bước Euler, đọc độ dốc ở đó, quay lại, rồi mới đi bước thật với trung bình của hai độ dốc. Với hai giờ đầu tiên, cách này cho $2\cdot0{,}05=0{,}1$ mét. Hồ cũng đã dâng 0,1 mét.

![Hình 3. Một bước, hai lần nhìn. Bước thử cho biết độ dốc ở đầu bên kia, còn bước thật thì lấy trung bình.](figs/03-vi.svg)

Đó là **phương pháp Heun**. Đây chính là quy tắc hình thang của Chương 13, bề rộng nhân với trung bình của hai đầu, đem dùng cho một đường cong mà ta còn chưa biết. Chỉ với bốn bước, mỗi bước hai giờ, phương pháp này cho 1,424 mét vào lúc tám giờ, và sai một milimét. Đi thêm bước thứ năm thì đường này vượt bậc cửa lúc 8 giờ 15 phút. Hai cách khớp nhau, một bên chừng 8 giờ 16, một bên 8 giờ 15, và Alice ghi lên một mảnh giấy: "tám giờ mười lăm".

Sai có một milimét thì cũng nhờ may, vì với cái hồ, bước cuối cùng bù lại một phần sai số của các bước trước. Để xem sai số nhỏ đi thế nào, ta lấy một chỉ dẫn đã biết nghiệm, $y'=y$ xuất phát từ 1, và nhìn vào thời điểm 1.

| Số bước | Sai số của Euler | Sai số của Heun |
|---:|---:|---:|
| 10 | 0,1245 | 0,0042 |
| 20 | 0,0650 | 0,00109 |
| 40 | 0,0332 | 0,00028 |

Với Euler, bước còn một nửa thì sai số còn một nửa, với Heun thì còn khoảng một phần tư, nên Heun có cấp 2. Về điều này, ở đây ta chỉ có cái bảng, và bảng không chứng minh được gì cho những chỉ dẫn khác. Với mọi chỉ dẫn đủ trơn thì điều đó cũng đúng, nhưng ở đây ta tạm tin mà không chứng minh.

![Hình 4. Phương pháp Euler cho y' = y xuất phát từ 1, ở đây vẽ đến thời điểm 2. Bước 0,5; 0,25; 0,1 lần lượt đi đến 5,06; 5,96; 6,73. Nghiệm đạt đến 7,39.](figs/04-vi.svg)

## Khi bước quá dài

Bước quá dài có thể gây ra chuyện tệ hơn là đến muộn. Một giọt trà rơi xuống giấy. Gọi $y$ là độ chênh của giọt trà so với căn phòng, lúc đầu là 10 độ. Một giọt như thế nguội rất nhanh. Giả sử chỉ dẫn là $y'=-20y$, thời gian tính bằng giờ. Oliver đi những bước dài một phần tám giờ, vì cậu thấy bảy phút rưỡi đâu có dài. Mỗi bước nhân với $1-20\cdot\frac18=-1{,}5$. Thế là theo các con số của cậu, giọt trà lúc đầu ấm hơn căn phòng 10 độ, rồi lạnh hơn 15 độ, rồi ấm hơn 22,5 độ, lạnh hơn 33,8 độ, ấm hơn 50,6 độ, và hết một giờ thì nóng hơn căn phòng 256 độ. Thật ra lúc đó giọt trà đã nguội như tờ giấy.

![Hình 5. Giọt trà. Bước quá dài thì các số nhảy từ bên này sang bên kia và lớn dần. Đường cong thật thì đi về 0.](figs/05-vi.svg)

Sức kéo về 0 rất mạnh, và bước dài thì lần nào cũng vọt quá đà xa hơn. Thừa số $1-20h$ phải nằm giữa −1 và 1, nên bước $h$ phải ngắn hơn một phần mười giờ, tức là sáu phút. Những chỉ dẫn bắt ta phải đi bước ngắn như thế gọi là chỉ dẫn cứng, và có những phương pháp khác dành cho chúng.

Thời tiết ngày mai cũng được tính theo kiểu này: một chỉ dẫn, một chỗ xuất phát, đi một bước, rồi nhìn lại. Phương pháp thì tinh vi hơn và có đến hàng triệu con số, nhưng ở đó cũng chẳng ai có công thức.

## Con đường đã đi

![Hình 6. Từ một bước có hai con đường đi tiếp: bước ngắn hơn, hoặc độ dốc tốt hơn. Lời nhắc ở dưới cùng áp dụng cho cả hai.](figs/06-vi.svg)

Mười một giờ đêm, bác Lummane lên đường với mảnh giấy trong tay. Từ đây đến làng 12,8 kilômét, và mỗi giờ bác đi một nửa quãng còn lại. Đến năm giờ sáng vẫn còn thiếu 200 mét, và lúc nào cũng sẽ còn thiếu. Thế là bác rút trong áo khoác xám ra một chiếc tù và. Trên nhà giặt không ai nghe được tiếng gì, nhưng họ thấy đèn ở cổng làng sáng lên, ngọn này rồi đến ngọn khác. Tám giờ mười lăm, nước hồ chầm chậm tràn qua bậc cửa, và gặp ngay cái bồn đầy nút bấc vẫn còn nguyên nước. Bây giờ phải tháo cạn cái bồn ấy. Phải rút nút bịt đáy bồn ở chỗ nào đây?

## Bí mật toán học

> **Phương pháp Euler.** Với $y'=f(x,y)$, $y(x_0)=y_0$ và bước $h>0$, đặt $x_k=x_0+kh$ và
> $$y_{k+1}=y_k+h\,f(x_k,y_k).$$
>
> **Định lý.** Cho $y$ là một nghiệm trên $[x_0,x_0+T]$ với $|y''|\le K$. Cho $f$ thỏa mãn điều kiện Lipschitz theo $y$ với hằng số $L>0$. Khi đó, với mọi $k$ thỏa mãn $kh\le T$,
> $$|y(x_k)-y_k|\le\frac{Kh}{2L}\left(e^{L(x_k-x_0)}-1\right).$$
>
> **Phương pháp Heun.** Với $s_1=f(x_k,y_k)$ và $s_2=f(x_k+h,\,y_k+hs_1)$, đặt $y_{k+1}=y_k+\frac h2(s_1+s_2)$.

Cách đọc các ký hiệu: $y(x_k)$ là giá trị thật tại $x_k$, còn $y_k$ là giá trị tính được. $K$ cho biết nghiệm uốn mạnh đến đâu, $L$ là hệ số của sợi dây. Cận này có thừa số $h$: bước còn một nửa thì cận còn một nửa. Điều kiện Lipschitz phải đúng cho mọi độ cao xuất hiện, cả giá trị thật lẫn giá trị tính được.

*Chứng minh.* Đặt $e_k=|y(x_k)-y_k|$. Theo công thức Taylor (Chương 9), $y(x_{k+1})=y(x_k)+h\,f(x_k,y(x_k))+r_k$ với $|r_k|\le\frac12Kh^2$. Ta trừ đi dòng của phương pháp Euler. Theo điều kiện Lipschitz,

$$e_{k+1}\le(1+hL)\,e_k+\tfrac12Kh^2.$$

Với $q=1+hL$ và $e_0=0$, từ đó suy ra $e_k\le\frac12Kh^2(1+q+\dots+q^{k-1})$. Tổng trong ngoặc là $\frac{q^k-1}{hL}$, và $q^k\le e^{hLk}=e^{L(x_k-x_0)}$.

Với cái hồ cho đến tám giờ, ta lấy được $K=0{,}05$ và $L=0{,}15$. Với $h=\frac14$, cận là khoảng 10 xentimét, còn sai số thật là 2,7. Cận là một lời hứa, và ở đây lời hứa khá dè dặt. Với giọt trà thì $L=20$, và thừa số $e^{20}$ làm cho lời hứa chẳng còn giá trị gì.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương pháp Euler | Đi thẳng, dừng, nhìn lại | Lấy con số từ một chỉ dẫn không có công thức |
| Cấp 1 | Sai số mỗi bước còn một phần tư, nhưng số bước gấp đôi | Biết chia đôi bước thì được lợi bao nhiêu |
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

**Sáu vạn người tính thời tiết ngày mai.** Năm 1922, Lewis Fry Richardson xuất bản cuốn *Weather Prediction by Numerical Process*. Trong đó ông lấy các phương trình của không khí và giải từng bước bằng con số. Tất cả đều phải tính bằng tay. Ông tính ra rằng cần 60 000 người thì mới có thời tiết ngày mai trước khi ngày mai đến.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Lewis Fry Richardson", MacTutor History of Mathematics, Đại học St Andrews.*

**Tính lại bằng tay.** Năm 1962, John Glenn sắp bay quanh Trái Đất. Đường bay của khoang tàu đã được máy điện tử tính sẵn. Ông đề nghị các kỹ sư nhờ Katherine Johnson đưa đúng những con số ấy qua đúng những phương trình ấy bằng tay, nghĩa là bấm từng phím trên chiếc máy tính cơ học ở bàn bà. "Nếu bà ấy bảo các con số ổn," bà nhớ ông đã nói, "thì tôi sẵn sàng lên đường." Ông đã bay, và chuyến bay thành công.

*Nguồn: NASA, "Katherine Johnson Biography", nasa.gov.*

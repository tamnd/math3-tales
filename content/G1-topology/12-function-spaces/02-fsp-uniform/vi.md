---
title: Bảng thủy triều của nhà vua
form: 2
quote: "Ta hỏi nước sâu bao nhiêu. Giờ thì chính ta cho các khanh biết bùn sâu bao nhiêu."
by: "Nhà vua Topolia, lúc một giờ đêm"
---

Nhà vua của Topolia thích đi thuyền ban đêm, vì trong bóng tối chẳng ai thấy ngài đang say sóng. Muốn vậy ngài phải có bảng thủy triều. Bến cảng thì nông, mà con thuyền chở cả ngai vàng nặng trĩu, phần nằm dưới nước khá sâu.

Ngài bèn đặt ông thủ thư Ascoli làm một cỗ máy báo độ sâu của nước vào bất cứ lúc nào trong ngày. Ông làm một cỗ, thấy còn sai chút ít, lại làm cỗ khác tốt hơn. Chẳng mấy chốc đã có cả một dãy máy thủy triều đánh số $1$, $2$, $3$, cứ thế mãi. Cậu bé Oliver được cử đi kiểm tra. Cậu đo mực nước lúc tám giờ sáng, lúc giữa trưa và lúc sáu giờ chiều. Máy số $1$ sai cả ba lần. Từ máy số $3$ trở đi, máy nào cũng đúng hoàn toàn ở cả ba giờ. Oliver thử đến máy số $12$, viết lên hộp hai chữ "tuyệt hảo" rồi gửi vào cung.

Một giờ đêm hôm sau, nhà vua ngồi giữa bãi bùn. Cỗ máy đã hứa một mực nước cao hơn thực tế đúng một mét.

Oliver đem các máy sau ra thử lúc một giờ. Từ máy số $24$ trở đi, máy nào cũng đúng. Vì sao một dãy máy rốt cuộc giờ nào cũng đúng, mà vẫn không có lấy một cỗ máy để nhà vua tin cậy?

![Hình 1. Thuyền của nhà vua lúc một giờ đêm. Đường nét đứt là mực nước mà máy số 12 đã hứa.](figs/01-vi.svg)

::: {.verse}
**Thuyền rồng mắc cạn**

| Một giờ, vua xuống thuyền rồng,
| Mang đàn, mang bánh, đèn lồng sáng trưng.
| Bảng ghi nước lớn, xin mừng,
| Thuyền ho một tiếng, rồi dừng, hết bơi.
|
| Bánh lăn, đàn ngã, vua ơi,
| Ghế nghiêng, trà đổ, miện rơi xuống sình.
| Quan rằng: bảng đúng, xin trình,
| Thử trưa, thử sáng, thật tình rất hay.
|
| Vua rằng: khéo lắm, nhưng nay
| Một giờ đêm, vẫn ngồi đây, giữa bùn.
:::

## Ngọn núi biết đi

Cô bé Alice không thử máy ở ba giờ. Cô vẽ sai số của từng máy trong suốt cả ngày, và thủ phạm lộ ra ngay. Trong sai số của máy nào cũng có một ngọn núi cao đúng một mét. Với máy số $n$, đỉnh núi nằm ở giờ thứ $\frac{12}n$, chân núi kết thúc ở giờ thứ $\frac{24}n$. Từ đó đến hết ngày, sai số bằng $0$.

| Máy | Sai số lúc 8 giờ | lúc 12 giờ | lúc 18 giờ | Sai số lớn nhất trong ngày | Xảy ra vào lúc |
|---|---:|---:|---:|---:|---|
| 1 | 0,67 m | 1 m | 0,50 m | 1 m | 12 giờ |
| 2 | 0,67 m | 0 | 0 | 1 m | 6 giờ |
| 3 | 0 | 0 | 0 | 1 m | 4 giờ |
| 12 | 0 | 0 | 0 | 1 m | 1 giờ |
| 720 | 0 | 0 | 0 | 1 m | 1 phút sau nửa đêm |

![Hình 2. Sai số của các máy 1, 2, 3 và 12. Ba đường nét đứt là ba lần kiểm tra của Oliver. Ngọn núi hẹp dần và dời sang trái, nhưng vẫn cao như cũ.](figs/02-vi.svg)

Hãy chọn một giờ bất kỳ sau nửa đêm và đứng đó mà đợi. Ngọn núi đi ngang qua, rồi không bao giờ trở lại. Tại từng giờ một, sai số hội tụ về $0$, còn đúng nửa đêm thì sai số lúc nào cũng bằng $0$. Trong truyện trước, điều này có tên là **hội tụ điểm**: ta đứng yên ở một số đưa vào rồi xem lần lượt từng máy. Dãy máy này qua được mọi phép thử kiểu ấy. Giả sử Oliver thử ở một triệu thời điểm thì từ một máy nào đó trở đi, cả triệu lần thử đều hoàn hảo. Khi ấy ngọn núi đứng giữa nửa đêm và lần thử đầu tiên của cậu.

![Hình 3. Với mỗi giờ, đây là máy đầu tiên mà từ đó trở đi sai số bằng 0. Càng gần nửa đêm, con số này càng lớn, vượt qua mọi mức. Còn đúng nửa đêm thì sai số luôn bằng 0, nên con số là 1.](figs/03-vi.svg)

## Hai chiếu chỉ

Quần áo còn chưa khô hẳn, nhà vua đã ban hai chiếu chỉ về máy thủy triều. Viên thư lại ăn lương theo số chữ buồn thiu, vì hai chiếu giống nhau gần như từng chữ.

| | Chiếu thứ nhất | Chiếu thứ hai |
|---|---|---|
| Viết rằng | Với mỗi giờ, có một con số mà từ máy mang số ấy trở đi, máy nào cũng sai chưa đến một gang tay vào giờ này | Có một con số mà từ máy mang số ấy trở đi, máy nào cũng sai chưa đến một gang tay vào mọi giờ |
| Chọn gì trước | Chọn giờ trước. Mỗi giờ có thể có con số riêng | Chọn con số trước. Con số ấy phải dùng được cho mọi giờ |
| Tên gọi | Hội tụ điểm | Hội tụ đều |
| Ngọn núi cao một mét | được phép | bị cấm |

Hai chiếu chỉ khác nhau ở thứ tự. Theo chiếu thứ nhất, mỗi giờ có một con số riêng. Theo chiếu thứ hai, cả ngày dùng chung một con số. Nhà vua cho phép sai một gang tay. Người khác có thể chỉ cho sai bằng một sợi tóc, hay ít hơn nữa. Nếu với mọi sai số cho phép, dù nhỏ đến đâu, chiếu thứ hai đều giữ được, ta nói dãy máy **hội tụ đều**. Sai số cho phép thường được ký hiệu là $\varepsilon$, còn con số chung là $N$. Chiếu chỉ khi ấy viết thế này: với mỗi $\varepsilon>0$ có một $N$ sao cho với mọi $n\ge N$ và mọi số đưa vào $x$, câu trả lời $f_n(x)$ cách $f(x)$ chưa đến $\varepsilon$.

Ta thử với các máy $\frac xn$, nhận những số từ $0$ đến $1$. Dãy này phải tiến về $0$. Cho sai số cho phép là $\varepsilon=0{,}1$. Câu trả lời của máy số $11$ không quá $\frac1{11}$, nhỏ hơn $0{,}1$, và các máy sau còn đáp nhỏ hơn nữa. Thế là $N=11$ dùng được cho mọi số đưa vào. Với $\varepsilon=0{,}01$ thì lấy $N=101$.

## Chiếc thước đo cả cỗ máy

Vẽ ra hình thì chiếu thứ hai rất dễ thấy. Ta vẽ đồ thị mong muốn, rồi vẽ quanh nó một dải rộng lên phía trên một khoảng $\varepsilon$ và xuống phía dưới một khoảng $\varepsilon$. Máy nào có cả đồ thị nằm trong dải thì đạt.

![Hình 4. Thủy triều thật ở giữa, bao quanh là một dải. Cỗ máy màu xanh ở trong dải suốt ngày. Cỗ máy màu cam ra ngoài một lúc ngắn, và thế là hỏng.](figs/04-vi.svg)

Ta đã có một chiếc thước đo được khoảng cách giữa cả hai cỗ máy, chứ không chỉ giữa hai câu trả lời. Xét mọi số đưa vào, xem hai câu trả lời lệch nhau bao nhiêu, rồi lấy độ lệch lớn nhất. Đó là khoảng cách $d(f,g)$. Hội tụ đều nghĩa là khoảng cách từ $f_n$ đến $f$ tiến về $0$. Máy thủy triều nào cũng cách sự thật đúng $1$ mét. Theo chiếc thước này, cả dãy chưa hề tiến lại gần thêm chút nào.

Sau đây là hai dãy khác, nhận các số từ $0$ đến $1$.

![Hình 5. Dải rộng một phần tư về mỗi phía của giới hạn. Bên trái, từ máy số 5 trở đi đồ thị của x/n nằm trong dải. Bên phải, dải nằm quanh số 0, riêng ở số 1 thì dải đứng quanh số 1. Đồ thị nào của dãy x, x², x³ cũng ra khỏi dải.](figs/05-vi.svg)

Máy $\frac xn$ lệch khỏi $0$ nhiều nhất ở số $1$, và độ lệch ấy là $\frac1n$. Khoảng cách tiến về $0$, đúng như ta vừa thấy. Còn máy $x^n$ thì so với giới hạn ghi trên tấm biển ở truyện 12.1: đáp $0$ với mọi số nhỏ hơn $1$, đáp $1$ với số $1$. Ở số $1$ độ lệch là $0$. Ở các số nhỏ hơn $1$ độ lệch là $x^n$, và khi $x$ sát $1$ thì độ lệch gần $1$ bao nhiêu cũng được. Với $x^2$, độ lệch là $0{,}810$ ở $0{,}9$, rồi $0{,}980$ ở $0{,}99$, rồi $0{,}998$ ở $0{,}999$.

Ở đây không có độ lệch nào là lớn nhất, vì không bao giờ chạm tới $1$. Gặp trường hợp ấy, ta lấy số nhỏ nhất mà không độ lệch nào vượt qua. Số đó gọi là **supremum**, hay cận trên đúng, viết là $\sup$, và ở đây nó bằng $1$. Nếu có độ lệch lớn nhất thì supremum chính là độ lệch ấy. Như thế, máy $x^n$ nào cũng cách giới hạn một khoảng bằng $1$, và dãy này không hội tụ đều.

Thủ phạm chỉ là đám số đứng sát bên số $1$. Nếu chỉ nhận các số từ $0$ đến $0{,}9$ thôi, độ lệch lớn nhất là $0{,}9^n$, và từ máy số $44$ trở đi nó nhỏ hơn $\frac1{100}$ cho tất cả các số ấy.

## Ba tấm ván

Giờ ta trả lời được câu hỏi mở đầu chương này, và nói được nhà vua lợi gì nhờ chiếu chỉ thứ hai. **Nếu những cỗ máy liên tục hội tụ đều thì giới hạn cũng liên tục.** Giới hạn ấy không có cú nhảy nào.

Lý do như sau, vẫn kể bằng chuyện thủy triều. Gọi $f$ là giới hạn của dãy. Ta muốn biết chắc $f$ không nhảy vào lúc giữa trưa. Có người đòi: quanh giữa trưa, $f$ phải lệch chưa đến $3$ xăng-ti-mét so với giá trị lúc giữa trưa. Ta chọn một máy $f_N$ mà vào mọi giờ đều cách $f$ chưa đến $1$ xăng-ti-mét. Máy này liên tục, nên có một khoảng thời gian ngắn quanh giữa trưa mà trong đó câu trả lời của nó thay đổi chưa đến $1$ xăng-ti-mét. Bây giờ lấy một thời điểm $t$ bất kỳ trong khoảng ngắn ấy, rồi đi từ $f(t)$ đến giá trị của $f$ lúc giữa trưa qua ba tấm ván.

![Hình 6. Đường đi từ f lúc t đến f lúc giữa trưa. Tấm ván nào cũng ngắn hơn 1 xăng-ti-mét, nên cả đường ngắn hơn 3 xăng-ti-mét.](figs/06-vi.svg)

Tấm thứ nhất đi từ giới hạn sang máy $f_N$ vào lúc $t$. Tấm thứ hai ở nguyên trên máy ấy và đi đến giữa trưa. Tấm thứ ba quay về giới hạn. Tấm nào cũng ngắn hơn $1$ xăng-ti-mét, nên $f(t)$ cách giá trị lúc giữa trưa chưa đến $3$ xăng-ti-mét. Ai chỉ cho phép sai số nhỏ hơn thì ta cắt ván ngắn hơn, mỗi tấm một phần ba sai số ấy.

Vậy chiếu thứ hai có ích ở chỗ nào? Ở tấm ván thứ nhất. Ta chọn máy trước, còn thời điểm $t$ đến sau. Nếu mỗi thời điểm có một con số riêng, cỗ máy ta chọn có thể còn quá sớm đối với $t$. Hãy thử với dãy $x^n$ ở số $1$ và chọn máy số $44$. Ở $0{,}999$ máy vẫn đáp $0{,}96$, còn giới hạn ở đó là $0$. Tấm ván thứ nhất dài gần bằng cả cú nhảy.

Nếu giới hạn của một dãy máy liên tục có cú nhảy, ta biết chắc dãy ấy không hội tụ đều. Oliver định lật ngược câu này: không có cú nhảy, thế thì hội tụ đều. Các máy thủy triều không đồng ý. Sai số của chúng hội tụ về $0$ vào từng giờ, mà không gì êm bằng hằng số $0$. Vậy mà nhà vua vẫn ngồi giữa bãi bùn.

## Một thư viện không để lạc máy nào

Ở Chương 11 có một vùng đất thủng lỗ. Trong Vương quốc Hữu Tỉ, các số $1$; $1{,}4$; $1{,}41$; $1{,}414$, vân vân, ngày càng dồn lại sát nhau, nhưng điểm mà chúng muốn đến là căn bậc hai của $2$ lại không phải phân số. Một vùng đất gọi là đầy đủ đối với chiếc thước của nó nếu mọi dãy dồn lại như vậy đều có giới hạn ở ngay trong vùng đất.

Liệu một thư viện có thể để lạc mất một cỗ máy theo kiểu ấy không? Giả sử những cỗ máy liên tục, trả lời bằng số thực, dồn lại sát nhau theo chiếc thước của ta. Khi đó, ở từng số đưa vào, các câu trả lời cũng dồn lại. Tập số thực không thủng lỗ, nên các câu trả lời ấy có giới hạn, và các giới hạn ở mọi số đưa vào ghép thành một cỗ máy $f$. Nhưng $f$ có phải là giới hạn theo chiếc thước của ta không? Giả sử từ máy số $50$ trở đi, hai máy bất kỳ lệch nhau không quá $1$ xăng-ti-mét ở mọi số đưa vào. Hãy nhìn máy số $50$ ở một số đưa vào. Câu trả lời của mọi máy sau đều cách câu trả lời của máy này không quá $1$ xăng-ti-mét, nên giới hạn của chúng cũng vậy. Ở số nào khác cũng thế. Vậy ở khắp nơi máy số $50$ cách $f$ không quá $1$ xăng-ti-mét, các máy sau cũng vậy. Muốn được $1$ mi-li-mét thì ta bắt đầu từ một số lớn hơn. Dãy hội tụ đều, và ba tấm ván bảo đảm rằng $f$ liên tục. Cỗ máy ấy đã có sẵn trong thư viện rồi.

![Hình 7. Bên trái, một dãy phân số dồn về một lỗ thủng. Bên phải, một dãy máy liên tục dồn về một cỗ máy có trong thư viện.](figs/07-vi.svg)

Ngày nào người ta cũng trông cậy vào chiếu chỉ thứ hai mà không hay biết. Không thể tính đúng sin của một góc $x$ chỉ bằng vài phép nhân, nhưng một máy tính nhỏ có thể dùng $x-\frac{x^3}6+\frac{x^5}{120}$ để thay. Với mọi góc từ $0$ đến góc vuông, sai số nhỏ hơn $0{,}005$. (Góc ở đây đo bằng radian, tức là độ dài cung của nó trên đường tròn bán kính $1$. Góc vuông bằng khoảng $1{,}571$.) Một mức sai số chung cho mọi góc, nên người dùng khỏi phải hỏi góc nào là góc nguy hiểm.

## Con đường đã đi

![Hình 8. Từ con thuyền mắc cạn đến giới hạn không có cú nhảy.](figs/08-vi.svg)

Ông Ascoli trở lại bàn thợ. Từ nay, hễ sai số của máy nào vượt quá một gang tay vào bất cứ lúc nào trong ngày, dù chỉ trong chốc lát, là ông bỏ máy ấy. Chưa hết tháng, nhà vua đã có một bảng thủy triều đáng tin. Viên thư lại chép hai chiếu chỉ dán lên tường trạm cảng, và tự bỏ tiền túi viết thêm mấy câu.

::: {.verse}
**Hai chiếu chỉ**

| Vua ban hai chiếu một ngày,
| Cũng từng ấy chữ, đổi thay chỗ nằm.
| Chiếu đầu, mỗi tiếng âm thầm
| Hẹn riêng một số, núi ngầm lẻn qua.
|
| Chiếu sau một số, và ta
| Đem dùng mọi lúc, núi già lùn đi.
| Cầu ba ván ngắn, lo chi:
| Đường liền một dải, lấy gì nhảy đâu.
:::

Một ngày có lúc bắt đầu và có lúc kết thúc. Đơn đặt hàng tiếp theo trên bàn ông Ascoli lại đến từ một xứ có con đường dài vô tận. Nếu ở một chỗ nào đó thật xa lúc nào cũng còn sai, ta có phải vứt cả tấm bản đồ đi không?

## Bí mật toán học

> **Định nghĩa.** Cho tập $X$, không gian metric $Y$ với khoảng cách $d$, và các hàm số $f_n,f\colon X\to Y$. Dãy $f_n$ **hội tụ đều** đến $f$ nếu với mỗi $\varepsilon>0$ có một $N$ sao cho $d(f_n(x),f(x))<\varepsilon$ với mọi $n\ge N$ và mọi $x\in X$.
>
> **Metric đều.** $\rho(f,g)=\displaystyle\sup_{x\in X}\min\{d(f(x),g(x)),1\}$. Hội tụ đều chính là hội tụ theo $\rho$.
>
> **Định lý.** Cho $X$ là không gian tô pô. Nếu mỗi $f_n$ liên tục và $f_n\to f$ đều thì $f$ liên tục. Vậy $C(X,Y)$ đóng trong $Y^X$ với metric đều.
>
> **Định lý.** Nếu $Y$ đầy đủ thì $Y^X$ và $C(X,Y)$ đầy đủ đối với metric đều.

Cách đọc các ký hiệu: $\min\{d,1\}$ là số nhỏ hơn trong hai số. Nó cắt mọi độ lệch ở mức $1$, vì ở vài thư viện hai hàm số có thể lệch nhau ngày càng nhiều, không có mức nào chặn lại, mà khoảng cách thì phải là một con số. Với những khoảng cách nhỏ, việc cắt này không thay đổi gì. Chữ $d$ ở đây là chiếc thước của $Y$, còn $\rho$ là chiếc thước cho hàm số, trong truyện viết là $d(f,g)$. Trong truyện ta không phải cắt: một hàm số liên tục trên một tập compact, chẳng hạn một ngày kể cả hai đầu mút, thì bị chặn và có giá trị lớn nhất.

Dãy nào hội tụ đều thì cũng hội tụ theo từng điểm, đến cùng một giới hạn. Chiều ngược lại sai, như với $x^n$ và ngọn núi. Trong hai định lý trên, không gian $X$ không cần phải compact.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hội tụ điểm mà không đều | Ngọn núi đi dần về nửa đêm | Đừng vội tin những phép thử lẻ |
| Hội tụ đều | Một con số cho cả ngày | Hứa được một điều cho mọi số đưa vào |
| Khoảng cách giữa hai hàm số | Dải bao quanh đồ thị | Biến thư viện thành vùng đất có thước đo |
| Supremum | Các độ lệch 0,810; 0,980; 0,998, vân vân | Đo khi không có độ lệch nào là lớn nhất |
| Giới hạn liên tục | Ba tấm ván | Biết giới hạn không có cú nhảy |
| Tính đầy đủ | Nửa bên phải của Hình 7 | Tìm ra hàm số mới bằng giới hạn |

## Thử nghĩ xem

1. Nhà vua quyết định chỉ đi thuyền sau sáu giờ sáng. Bây giờ các máy thủy triều trong truyện có hội tụ đều không?
2. Trong chứng minh bằng ba tấm ván, ta chỉ dùng một máy $f_N$ của dãy. Vậy cần cả dãy để làm gì?
3. Người ta sửa các máy thủy triều sao cho ngọn núi ở giờ thứ $\frac{12}n$ chỉ còn cao $\frac1n$ mét. Dãy có hội tụ đều không, và người trông cảng có cần biết ngọn núi nằm ở đâu không?

::: {.answers}
**Lời giải.** 1. Có. Ngọn núi của máy số $n$ kết thúc ở giờ thứ $\frac{24}n$. Từ máy số $4$ trở đi, giờ ấy là sáu giờ hoặc sớm hơn, nên sau sáu giờ mọi sai số đều bằng $0$, và một con số dùng được cho tất cả các giờ này. 2. Cần cả dãy vì người ta có thể chỉ cho phép sai số nhỏ hơn. Với $3$ xăng-ti-mét, một máy là đủ. Với $3$ mi-li-mét, ta phải lấy máy tốt hơn, và dãy có sẵn máy cho mọi sai số cho phép. 3. Có, vì sai số lớn nhất là $\frac1n$ mét và tiến về $0$. Người trông cảng chỉ cần biết con số ấy, không cần biết ngọn núi nằm ở đâu. Có một mức sai số chung thì tiện ở chỗ ấy.
:::

## Ghi chú lịch sử

**Một ngoại lệ cho định lý của Cauchy.** Trong một cuốn giáo trình thời ấy, Cauchy viết rằng tổng hội tụ của vô hạn hàm số liên tục là một hàm số liên tục. Niels Henrik Abel ghi ở một chú thích cuối trang rằng theo ông, định lý này có ngoại lệ, và đưa ra một ví dụ: chuỗi $\sin x-\frac12\sin2x+\frac13\sin3x$, vân vân, có cú nhảy tại mọi bội lẻ của $\pi$. Cái tên hội tụ đều đến sau. George Stokes năm 1847 và Philipp von Seidel năm 1848 trình bày khái niệm này trên sách báo, rồi đến Cauchy năm 1853. Karl Weierstrass đã viết về khái niệm này trước họ, năm 1841, và nhờ ông mà cả ý tưởng lẫn tên gọi được mọi người biết đến. Trước đó, người ta hay đọc hai chiếu chỉ thành một.

*Nguồn: "Œuvres complètes de Niels Henrik Abel", tập 1, chú thích trong bài về chuỗi nhị thức; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (U)", dẫn lời G. Birkhoff và E. Kreyszig.*

**Cỗ máy vẽ thủy triều.** Ngày trước, bảng thủy triều phải tính bằng tay. Năm 1872, Huân tước Kelvin đề nghị giao việc ấy cho một cỗ máy, và Edward Roberts góp phần làm ra chiếc đầu tiên. Một sợi dây luồn trên luồn dưới qua nhiều ròng rọc. Mỗi ròng rọc di động lên xuống như một con triều đơn giản, sợi dây cộng mọi chuyển động ấy lại, và cây bút chì ở đầu dây vẽ đường cong lên một cái trống đang quay. Chỉnh xong cho một bến cảng, máy vẽ liền thủy triều của cả năm. Câu trả lời của máy là cả một hàm số, vẽ hẳn trên giấy.

*Nguồn: "Tide", Encyclopædia Britannica, ấn bản lần thứ 11, 1911.*

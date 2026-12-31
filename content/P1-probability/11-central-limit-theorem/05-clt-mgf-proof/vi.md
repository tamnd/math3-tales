---
title: Sao cứ là ngọn đồi này
form: 2
quote: "Tôi bỏ vào hai cái mũ, lấy ra một cái, mà chẳng phải cái nào trong hai cái ấy. Tôi vẫn đang nghĩ."
by: "Một quý ông ở quầy đồ cũ"
---

Ở quầy đồ cũ, giữa đống đèn và áo khoác, có một chiếc hộp gắn tay quay. Trên nóc hộp có hai cái phễu, dưới đáy có một ngăn kéo, và mặt trước dán một tờ giấy: *Bỏ vào hai, lấy ra một. Lấy ra mà y nguyên như lúc bỏ vào thì được trả lại tiền.* Ông quản chợ đọc mà không yên lòng. Ở chợ của ông, giấy đã dán thì phải đúng, tiền đã hứa thì phải có sẵn. Vì vậy ông muốn biết quầy này sẽ phải trả tiền bao nhiêu lần. Liệu có thứ gì bỏ vào chiếc hộp này mà lấy ra vẫn y như cũ không?

![Hình 1. Chiếc hộp có tay quay. Hai bản của một phân phối đi vào từ phía trên, một phân phối đi ra ở phía dưới.](figs/01-vi.svg)

Hộp chỉ nhận phân phối. Ai có một phân phối với trung bình 0 và độ lệch chuẩn 1 đều được bỏ vào. Hộp lấy hai số ngẫu nhiên độc lập cùng theo phân phối ấy, cộng lại, rồi chia tổng cho $\sqrt2$. Trong ngăn kéo là phân phối của kết quả. Vì sao lại chia cho $\sqrt2$? Vì phương sai của các biến độc lập cộng với nhau, $1+1=2$, nên độ lệch chuẩn của tổng là $\sqrt2$. Chia xong, độ lệch chuẩn trở về 1. Vậy về trung bình và độ lệch chuẩn thì hộp không ăn gian ai cả. Còn hộp làm gì với hình dáng thì lại là chuyện khác.

## Trả lại tiền

Alice bỏ vào một đồng xu ghi hai số $1$ và $-1$. Hai đồng cộng lại được 2, 0, 0 hoặc $-2$, thế là trong ngăn kéo nằm một phân phối có ba chỗ thay vì hai: $\sqrt2$, 0 và $-\sqrt2$, với các xác suất 1/4, 1/2 và 1/4. Không y nguyên, nên không được trả tiền. Vòng quay của chợ với các phần 0, 0, 0, 1 và 4 cũng được đưa về trung bình 0, độ lệch chuẩn 1 rồi bỏ vào, và khi ra thì có sáu chỗ. Bỏ thứ gì vào cũng ra thứ khác, xem chừng quầy hàng có thể yên tâm.

Rồi Oliver bỏ ngọn đồi vào. Ta đem ngọn đồi lên chiếc cân của truyện 11.4. Móc áo của ngọn đồi là $e^{t^2/2}$. Hộp chia cho $\sqrt2$, nên mỗi bản trong hai bản được cân tại $t/\sqrt2$, và cho $e^{t^2/4}$. Hai bản độc lập với nhau, vậy ta nhân:

$$e^{t^2/4}\cdot e^{t^2/4}=e^{t^2/2}.$$

Vẫn là chiếc móc áo ấy, vậy vẫn là phân phối ấy. Ngọn đồi đi vào, ngọn đồi đi ra. Quầy hàng trả tiền, và Oliver lại bỏ ngọn đồi vào lần nữa.

Chuyện chưa dừng ở đó. Có người lấy vòng quay từ ngăn kéo ra, bỏ vào hộp thêm lần nữa, rồi lần nữa. Sau một lượt, trong đó là tổng của hai lần quay, sau hai lượt là bốn lần, sau ba lượt là tám lần, lần nào cũng chia cho căn bậc hai thích hợp. Sau $k$ lượt thì có $n=2^k$ lần quay, và ngăn kéo chứa đúng tổng đã chuẩn hóa $Z_n$ của truyện 11.1.

![Hình 2. Ở trên, vòng quay đi qua hộp bốn lượt, và số lần quay trong đó là 1, 2, 4, 8 và 16. Ở dưới, ngọn đồi đi qua hộp mà không hề hấn gì.](figs/02-vi.svg)

Sau bốn lượt, nhìn qua đã có thể nhầm với ngọn đồi, và quầy hàng bắt đầu lo. Nếu phân phối nào rốt cuộc cũng thành ngọn đồi thì sớm muộn gì phân phối nào cũng ra khỏi hộp gần như y nguyên. Bàn đinh, vòng quay và các đồng xu đã cho ta thấy như vậy. Bây giờ ta muốn biết lý do. Vì sao chiếc hộp vứt bỏ hình dáng của vòng quay, và vì sao lại dừng ở đúng ngọn đồi này?

::: {.verse}
**Chiếc hộp tay quay**

| Hai con xúc xắc bỏ vào,
| Quay xong lấy được mái cao hai chiều.
| Hai căn mái nhọn quay đều,
| Góc mòn, cạnh nhẵn, ít nhiều cong cong.
| Riêng đồi cứ việc quay vòng,
| Vào sao, ra vậy, như không có gì.
| Tiền kia đã hứa thì chi,
| Trăm hình chỉ một, đồi thì trả ngay.
:::

## Một chiếc móc áo làm bằng gì

Ta tháo rời móc áo của một số ngẫu nhiên $Y$. Số $Y$ có trung bình 0, độ lệch chuẩn 1, và có móc áo trên một khoảng quanh số 0. Vặn núm cân tới một số $s$ nhỏ. Giải tích cho ta chuỗi

$$e^{u}=1+u+\frac{u^2}2+\frac{u^3}6+\dots$$

Đặt $u=sY$ rồi lấy trung bình từng phần. Chương 9 đã chỉ ra rằng với phân phối có móc áo thì được phép làm thế. Vậy móc áo là

$$1+s\cdot\text{trung bình}+\frac{s^2}2\cdot\text{trung bình của }Y^2+\frac{s^3}6\cdot\text{trung bình của }Y^3+\dots$$

Đây là một bản kê hành lý. Phần thứ nhất cho biết phân phối đứng ở đâu. Phần thứ hai cho biết phân phối rộng chừng nào. Phần thứ ba chứa mọi thứ lệch lạc: nếu phân phối có đuôi bên phải dài hơn thì lập phương của những số lớn sẽ thắng, và trung bình của $Y^3$ là số dương. Các phần sau nữa mô tả những nét nhỏ hơn.

Tổng của $n$ số như thế được chia cho $\sqrt n$, nên mỗi số được cân tại $s=t/\sqrt n$. Rồi ta nhân $n$ chiếc móc áo bằng nhau. Với những số gần 1, nói nôm na là phần dư ra ngoài số 1 được lấy $n$ lần. Vì thế phần chứa $s$ được nhân với $n/\sqrt n$, phần chứa $s^2$ được nhân với $n/n$, cứ thế tiếp tục.

| Phần | Nói về điều gì | Hệ số khi có n số | Sau mười lượt, n = 1024 |
|---|---|---:|---:|
| s | trung bình | √n | 32 |
| s² | độ rộng | 1 | 1 |
| s³ | độ lệch lạc | 1/√n | 0,031 |
| s⁴ | nét nhỏ hơn | 1/n | 0,001 |

Bí mật của chiếc hộp nằm gọn trong một cột. Phần thứ nhất lớn mãi không dừng. Vì vậy phải trừ trung bình đi từ trước, kẻo mọi thứ chạy mất. Phần thứ hai có hệ số 1, và chỉ riêng phần này đi qua hộp mà không sứt mẻ. Phần thứ ba nhỏ dần sau mỗi lượt, phần thứ tư nhỏ còn nhanh hơn, và mọi phần sau cũng vậy. Vòng quay mất hình dáng chẳng phải vì xui xẻo. Hình dáng ấy gắn với những lũy thừa của $s$ không qua nổi hộp.

![Hình 3. Chiếc hộp làm gì với bốn phần. Chỉ độ rộng là giữ nguyên.](figs/03-vi.svg)

"Vậy chỉ còn lại độ rộng," Oliver nói, "mà thứ nào cũng có độ rộng bằng 1." Đúng thế. Trung bình của $Y^2$ chính là phương sai, vì trung bình của $Y$ là 0, và phương sai ấy bằng 1. Ở mỗi số, phần còn lại là $1+\frac{s^2}2$, tức là

$$1+\frac{t^2}{2n}.$$

Đến đây thì bổ đề của truyện 11.4 vào việc, cái bổ đề có ngoặc bò dần về 1 và số mũ lớn dần. Nếu $c_n$ ổn định về $c$ thì $\left(1+\frac{c_n}n\right)^n$ tiến tới $e^c$. Ở đây $c_n$ là $\frac{t^2}2$ cộng với những phần đang tắt dần, cho nên

$$\left(1+\frac{c_n}n\right)^n\to e^{t^2/2}.$$

Đó là móc áo của ngọn đồi. Theo định lý liên tục, các phân phối cũng tiến tới ngọn đồi, và vì ngọn đồi không có chỗ nhảy nên độ chênh lớn nhất tiến tới 0. Đó chính là định lý giới hạn trung tâm cho mọi phân phối có móc áo. Ta đã chứng minh xong, chỉ trừ định lý liên tục là điều ta tạm tin.

## Vòng quay trên bàn cân

Hãy theo dõi vòng quay tại $t=1$. Với một lần quay, lấy số bánh trừ 1 rồi chia cho 1,549, ta được $-0{,}645$ ba lần, 0 một lần và 1,936 một lần. Trung bình của các lập phương là 1,291. Vậy phần lệch lạc là $1{,}291/6=0{,}215$ khi quay một lần, còn khi quay $n$ lần thì chia cho $\sqrt n$.

| Số lần quay n | Phần độ rộng | Phần lệch lạc | c, gộp mọi phần | Móc áo |
|---:|---:|---:|---:|---:|
| 1 | 0,5 | 0,2152 | 0,9015 | 1,9015 |
| 16 | 0,5 | 0,0538 | 0,5621 | 1,7376 |
| 100 | 0,5 | 0,0215 | 0,5228 | 1,6844 |
| 10 000 | 0,5 | 0,0022 | 0,5022 | 1,6523 |
| ngọn đồi | 0,5 | 0 | 0,5 | 1,6487 |

Khi quay một lần, các phần nhỏ hơn vẫn còn đáng kể, bằng $0{,}9015-0{,}5-0{,}2152$, nhưng đến 100 lần quay thì chỉ còn 0,0013. Từ đó trở đi, chính phần lệch lạc giữ vòng quay cách xa ngọn đồi, và phần này tắt chậm. Muốn phần ấy nhỏ đi mười lần thì phải quay nhiều gấp trăm lần. Với đồng xu, phần thứ ba bằng 0 ngay từ đầu, vì bên trái và bên phải như nhau. Vì vậy các đồng xu mới nhanh đến thế.

![Hình 4. Lôgarit của móc áo, với đồng xu và với vòng quay. Đường nét đứt là của ngọn đồi. Đồng xu tiến tới từ phía dưới, còn vòng quay tiến tới chậm hơn.](figs/04-vi.svg)

## Vòng quay trong gương

Giờ thì tính sổ. Ở đầu chợ bên kia vừa xuất hiện một vòng quay thứ hai, ghi 2, 2, 2, 1 và $-2$. Quay vào phần cuối cùng thì khách phải mang trả hai chiếc bánh, và đã có mấy vụ to tiếng. Trung bình là $(2+2+2+1-2)/5=1$, vẫn như cũ. Khoảng cách tới trung bình là 1, 1, 1, 0 và $-3$, nên phương sai là $12/5=2{,}4$, cũng vẫn như cũ. Hình dáng thì đúng là vòng quay thứ nhất soi trong gương. Phần lệch lạc của vòng quay này là $-0{,}215$.

Vòng quay mới cần bao nhiêu bánh cho một trăm khách? Định lý bảo rằng chẳng ai phải tính lại từ đầu. Trung bình và phương sai bằng nhau thì ngọn đồi vẫn là ngọn đồi ấy, và 131 chiếc bánh cũng là số nên đặt ở đây.

| Cần hơn | Vòng quay thứ nhất | Vòng quay trong gương | Ngọn đồi |
|---|---:|---:|---:|
| 131 bánh cho 100 khách | 0,024 | 0,017 | 0,021 |
| 462 bánh cho 400 khách | 0,024 | 0,020 | 0,022 |

(Các số này được cộng ở nơi khác, và ngọn đồi được tính bằng những tấm ván của truyện 11.3.) Một vòng quay nằm cao hơn ngọn đồi, vòng kia nằm thấp hơn, vì hai phần lệch lạc trái dấu nhau. Khách đông lên thì cả hai xích lại gần. Định lý có ích chính ở chỗ này. Với một đống thật lớn, ta không cần biết cả phân phối của từng món. Ta chỉ cần hai con số của phân phối ấy.

![Hình 5. Hai vòng quay, mỗi vòng kèm phân phối của một lần quay, và ở dưới là phân phối của một trăm lần quay. Trung bình và phương sai bằng nhau, nên chung một ngọn đồi.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Đường đi từ chiếc hộp đến chứng minh.](figs/06-vi.svg)

::: {.verse}
**Hành lý**

| Trung bình là chiếc rương,
| Càng đi càng nặng thêm.
| Phải cất rương ở lại
| Trước khi bước qua thềm.
|
| Độ rộng là chiếc túi
| Qua cổng vẫn như xưa.
| Chiếc ô cong ngắn lại
| Qua mỗi cổng, như đùa.
|
| Mũ với lông mất trước,
| Chẳng ai đứng chờ ai.
| Lên tới đồi, mở túi:
| Giống nhau cả trong ngoài.
:::

Tối hôm ấy, ông quản chợ vẫn để nguyên tờ giấy trên hộp. Ông chỉ viết thêm hai chữ *lần đầu*. Nhưng chiếc hộp lúc nào cũng nhận hai bản của cùng một phân phối, còn chiếc móc trống trên tường phòng làm việc thì chưa từng được bỏ vào, vì không có móc áo thì lấy gì mà tháo rời. Ở một cái chợ thật, táo, đèn và cá nằm chung trên một bàn cân. Ngọn đồi còn lại gì nếu các số hạng không giống nhau, và nếu chẳng có móc áo nào để treo?

## Bí mật toán học

> **Định lý giới hạn trung tâm, dạng dùng hàm sinh mômen.** Cho $X_1,X_2,\dots$ độc lập, cùng phân phối, có trung bình $\mu$ và phương sai $\sigma^2>0$. Giả sử $\mathbb E\left[e^{tX_1}\right]$ hữu hạn trên một khoảng quanh số 0. Khi đó với mọi $x$
>
> $$\mathbb P\left(\frac{S_n-n\mu}{\sigma\sqrt n}\le x\right)\to\int_{-\infty}^x\frac1{\sqrt{2\pi}}e^{-u^2/2}\,du,$$
>
> và độ chênh lớn nhất giữa hai vế tiến tới 0.
>
> **Chứng minh trong ba hàng.** Đặt $Y=(X-\mu)/\sigma$ và cố định $t$. Khi đó
>
> $$M_Y(s)=1+\frac{s^2}2+(\text{phần dư nhỏ so với }s^2),$$
>
> $$M_{Z_n}(t)=M_Y\left(\frac t{\sqrt n}\right)^n=\left(1+\frac{c_n}n\right)^n,\qquad c_n\to\frac{t^2}2,$$
>
> nên $M_{Z_n}(t)\to e^{t^2/2}$, và định lý liên tục cho ta kết quả.

Cách đọc các ký hiệu: $S_n$ là tổng của $n$ số đầu tiên, $Z_n$ là tổng đã chuẩn hóa. $M_Y(s)$ là móc áo của một số trên chiếc thước độ lệch chuẩn. "Nhỏ so với $s^2$" nghĩa là phần dư chia cho $s^2$ tiến tới 0 khi $s$ tiến tới 0, với vòng quay thì phần dư bắt đầu bằng $0{,}215\,s^3$. Tính độc lập được dùng khi ta nhân, còn việc cùng phân phối được dùng khi tích ấy trở thành lũy thừa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cộng hai ngọn đồi rồi co lại, vẫn ra ngọn đồi | Được trả lại tiền | Thấy vì sao ngọn đồi có thể là bến cuối |
| Móc áo gồm nhiều phần | Bản kê hành lý | Tách riêng trung bình, độ rộng và hình dáng |
| Chỉ phần chứa s² có hệ số 1 | Chiếc túi giữ nguyên cân nặng | Hiểu vì sao những thứ khác không còn lại |
| Phần lệch lạc giảm như 1 chia căn n | Quay gấp trăm lần, sai số còn một phần mười | Ước chừng tốc độ tiến tới ngọn đồi |
| Chỉ trung bình và phương sai là đáng kể | Vòng quay trong gương | Hai vòng quay chung một đơn hàng |

## Thử nghĩ xem

1. Người ta đóng nhầm chiếc hộp, nên hộp chia cho 2 chứ không chia cho $\sqrt2$. Một phân phối có trung bình 0 và độ lệch chuẩn 1 đi qua chiếc hộp ấy hết lượt này đến lượt khác thì ra sao?
2. Một con xúc xắc có trung bình 3,5. Có người quên trừ số đó đi. Phần hành lý nào sẽ gây chuyện, và ta sẽ thấy gì?
3. Giả sử một phân phối có móc áo, trung bình 0 và độ lệch chuẩn 1, ra khỏi chiếc hộp đúng mà vẫn y nguyên. Vì sao phân phối ấy phải là ngọn đồi?

::: {.answers}
**Lời giải.** 1. Mỗi lượt, độ lệch chuẩn được nhân với $\sqrt2/2=0{,}71$, nên tiến tới 0, và toàn bộ xác suất dồn về gần số 0. Sau $k$ lượt, đó chính là trung bình của $2^k$ số, và ta gặp lại luật số lớn ở chương 10. 2. Phần thứ nhất, phần có hệ số $\sqrt n$. Tổng chia cho $\sqrt n$ khi ấy có trung bình $3{,}5\sqrt n$, và chạy mất về bên phải. 3. Đã y nguyên một lần thì lần nào cũng y nguyên. Nhưng theo định lý, sau nhiều lượt phân phối ấy phải gần ngọn đồi bao nhiêu tùy ý. Một phân phối đứng yên mà lại gần bao nhiêu tùy ý thì ngay từ đầu đã ở đó rồi.
:::

## Ghi chú lịch sử

**Một định lý được tìm ra hai lần.** Alan Turing sinh năm 1912 ở London. Năm 1935, King's College ở Cambridge bầu ông làm thành viên nhờ một luận văn có tên "On the Gaussian error function" (Về hàm sai số Gauss). Trong luận văn ấy, ông chứng minh định lý giới hạn trung tâm. Định lý này đã được tìm ra trước đó ít lâu, nhưng ông không biết và đã tự mình khám phá lại. Năm sau, ông công bố bài báo về các số tính được, và ngày nay công trình của ông được coi là nền móng của khoa học máy tính. Một chứng minh cũ hơn dùng hàm đặc trưng: Aleksandr Lyapunov đưa ra trong hai bài báo các năm 1900 và 1901.

*Nguồn: J. J. O'Connor và E. F. Robertson, Alan Mathison Turing, và Aleksandr Mikhailovich Lyapunov, MacTutor, Đại học St Andrews.*

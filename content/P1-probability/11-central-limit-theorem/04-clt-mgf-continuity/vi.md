---
title: So những chiếc móc áo
form: 2
quote: "Mỗi ngày tôi bán trung bình hai cây kèn tuba. Còn cây kèn trung bình kêu ra sao thì xin đừng hỏi."
by: "Hàng kèn tuba trong chợ"
---

Sáng hôm sau, trước cổng chợ có hai chiếc thùng từ nhà lưu trữ gửi tới, và trên mỗi thùng dán một tờ giấy: *Mở thùng nào, nộp một bánh phô mai cho thùng ấy.* Ông quản chợ chỉ có đúng một bánh phô mai. Ông đã hỏi nhà lưu trữ một câu tưởng chừng vô hại. Hàng kèn tuba mỗi ngày bán trung bình được hai cây, và ông muốn biết bao lâu lại có một ngày không bán được cây nào. Khổ nỗi ông không rõ chợ có bao nhiêu khách, nên ông xin luôn câu trả lời cho hai khách, cho ba khách, cho bốn khách, cứ thế đến mười nghìn khách. Thùng thứ nhất ghi PHÂN PHỐI. Bên trong là gần mười nghìn bảng với tổng cộng năm mươi triệu con số, và chiếc xe chở thùng đã lún xuống đất. Thùng thứ hai ghi MÓC ÁO, lấy một ngón tay cũng nhấc lên được. Ông nên trả phô mai cho thùng nào?

![Hình 1. Hai chiếc thùng và một bánh phô mai. Thùng bên trái chứa đủ mọi con số, thùng bên phải chỉ chứa những đường cong.](figs/01-vi.svg)

Trước hết là mô hình. Có $n$ khách. Mỗi người mua một cây kèn với xác suất $2/n$, độc lập với những người khác. Vậy trung bình mỗi ngày bán được $n\cdot\frac2n=2$ cây, dù khách đông hay vắng. Chỉ còn phải xem phần còn lại của phân phối có gần như giữ nguyên không.

## Móc áo là gì

Chọn một số $t$, cho mỗi giá trị $x$ của phân phối một trọng lượng $e^{tx}$, rồi lấy trung bình các trọng lượng: trung bình ấy, tính cho từng số $t$, là chiếc móc áo của phân phối. Cái tên có từ chương 9, nơi mọi xác suất của một phân phối được treo như những tấm thẻ lên cùng một đường cong. Hãy lấy vòng quay của chợ, có năm phần bằng nhau ghi 0, 0, 0, 1 và 4. Với $t=\frac12$, các trọng lượng như sau.

| Phần ghi số | 0 | 0 | 0 | 1 | 4 | Trung bình |
|---|---:|---:|---:|---:|---:|---:|
| Trọng lượng | 1 | 1 | 1 | 1,65 | 7,39 | 2,41 |

Khi $t$ lớn, những số lớn trở nên rất nặng. Khi $t$ nhỏ hơn 0, những số lớn nhẹ bẫng, và các số nhỏ mới đáng kể. Mỗi số $t$ nhìn phân phối theo một cách khác, và nếu vẽ trọng lượng trung bình ở phía trên từng số $t$, ta được một đường cong. Tên đầy đủ của đường cong này là **hàm sinh mômen**, và người ta viết:

$$M(t)=\text{trung bình của }e^{tX}.$$

![Hình 2. Trọng lượng của năm phần trên vòng quay khi t = 1/2. Bốn chiếc bánh nặng hơn tất cả các phần khác gộp lại.](figs/02-vi.svg)

Ta mang theo hai điều từ chương 9. Cộng các biến ngẫu nhiên độc lập thì nhân các móc áo của chúng. Và nếu hai phân phối có cùng một móc áo hữu hạn trên một khoảng nào đó quanh số 0 thì chúng là một.

Ông quản chợ chỉ cần *gần như* cùng một. Alice đề nghị cân mỗi phân phối một lần rồi so kết quả, và vì $t=0$ là số dễ nhất, cô chọn $t=0$. Vòng quay nặng 1. Kèn tuba nặng 1. Cả chợ, thứ gì cũng nặng 1. Oliver đã đoán trước chuyện này: $e^{0\cdot x}$ bằng 1 với mọi $x$, nên ở số 0, tất cả móc áo đều treo trên cùng một chiếc đinh. Phải nhìn sang cả hai bên chiếc đinh ấy.

![Hình 3. Ba chiếc móc áo: mỗi khách đúng một chiếc bánh, vòng quay của chợ, và kèn tuba. Ở số 0, cả ba đều cao bằng 1. Ngay bên cạnh, chúng tách nhau ra.](figs/03-vi.svg)

Nhìn sang mỗi bên bao xa? Một khoảng nhỏ là đủ, và đây là điều mới của hôm nay. Nếu móc áo của một dãy phân phối tiến tới móc áo của một phân phối, tại mỗi $t$ trong một khoảng nhỏ quanh số 0, thì chính các phân phối ấy cũng tiến tới phân phối này, theo đúng nghĩa của truyện 11.2: xác suất "không quá $x$" tiến tới giá trị cần có tại mọi chỗ giới hạn không nhảy. Đó là **định lý liên tục**.

Định lý này ta tạm tin. Chứng minh đầy đủ nằm trong quyển về độ đo và xác suất (P3), nhưng có thể nói trước chứng minh ấy phải làm gì. Một là phải chỉ ra rằng không có phần xác suất nào chạy trốn ra những số thật lớn. Ở phần sau, với hàng kèn, ta sẽ thấy các móc áo ngăn được việc này ra sao. Hai là, giả sử một số phân phối trong dãy tiến tới phân phối này, một số khác lại tiến tới phân phối kia. Khi ấy cả hai đích có cùng một móc áo, mà hai phân phối khác nhau thì không thể chung một móc áo. Ông quản chợ gói bánh phô mai lại, thở dài, rồi nộp cho chiếc thùng nhẹ.

::: {.verse}
**Chung một chiếc đinh**

| Treo lên một chiếc vòng quay,
| Treo thêm hàng bánh, treo ngay hàng kèn.
| Số không, một dãy đua chen,
| Chung nhau một chiếc đinh đen trên tường.
| Rời đinh, mỗi chiếc một đường,
| Chiếc lên dốc đứng, chiếc thường thoải thôi.
| Hai bên đinh, móc sát rồi,
| Thì hai phân phối cũng ngồi gần nhau.
:::

## Nhân mãi một số gần bằng 1

Trong thùng có một mảnh giấy, trên giấy chỉ ghi $e^{2(e^t-1)}$. Công thức ấy từ đâu ra? Một người khách không mua gì với xác suất $1-\frac2n$, trường hợp này nặng 1, và mua một cây kèn với xác suất $\frac2n$, trường hợp này nặng $e^t$. Vậy móc áo của người ấy là

$$\left(1-\frac2n\right)\cdot1+\frac2n\cdot e^t=1+\frac{2(e^t-1)}n.$$

Các vị khách độc lập với nhau, nên ta nhân $n$ chiếc móc áo giống hệt nhau, và được một lũy thừa:

$$\left(1+\frac{2(e^t-1)}n\right)^n.$$

Khách càng đông thì lũy thừa này đi về đâu? Oliver bảo về 1, vì cái trong ngoặc tiến tới 1, mà 1 nhân mãi với 1 vẫn là 1. Alice bảo một số cố định lớn hơn 1 mà cứ tự nhân mãi thì sẽ vượt qua mọi giới hạn. Cả hai câu đều đúng, nhưng không câu nào hợp với chuyện này: cái trong ngoặc chẳng bao giờ bằng hẳn 1, mà cũng không cố định. Xét trường hợp đơn giản nhất $\left(1+\frac1n\right)^n$: với $n=10$ được 2,594, với 100 được 2,705, với 1000 được 2,717, và giới hạn là $e=2{,}718\dots$. Lôgarit cho thấy vì sao. Khi $u$ nhỏ, $\ln(1+u)$ gần bằng $u$, nên $n$ lần lôgarit của $1+\frac cn$ gần bằng $n\cdot\frac cn=c$. Do đó

$$\left(1+\frac cn\right)^n\to e^c.$$

Điều này vẫn đúng khi $c$ còn thay đổi chút ít theo $n$, miễn là cuối cùng $c$ ổn định về một số cố định. Ngày mai ta sẽ cần đến. Với kèn tuba, $c$ là $2(e^t-1)$, và giới hạn là $e^{2(e^t-1)}$. Chẳng hạn tại $t=1$ thì $c=3{,}44$, và giới hạn bằng 31,08.

| Số khách n | t = −1 | t = 1/2 | t = 1 |
|---:|---:|---:|---:|
| 10 | 0,26 | 3,39 | 19,18 |
| 100 | 0,28 | 3,63 | 29,34 |
| 1000 | 0,28 | 3,66 | 30,90 |
| giới hạn | 0,28 | 3,66 | 31,08 |

Ở đây ta cũng thấy vì sao không phần xác suất nào chạy trốn được. Tại $t=1$, không móc áo nào trong bảng cao quá 31,08. Nhưng mỗi trường hợp bán từ mười cây kèn trở lên nặng ít nhất $e^{10}\approx22\,000$. Vậy dù có bao nhiêu khách, xác suất của một ngày như thế cũng không quá $31{,}08/22\,000$, khoảng 0,0014.

![Hình 4. Móc áo của hàng kèn tuba khi có 4, 10 và 100 khách, cùng đường cong mà chúng tiến tới. Khung nhỏ vẽ phần bên trái, cao gấp 15 lần.](figs/04-vi.svg)

Giới hạn ấy là móc áo của ai? Của phân phối Poisson với trung bình 2, mà ta đã gặp ở chương 5: số $k$ có xác suất $e^{-2}\,2^k/k!$. Muốn tìm móc áo của phân phối này, ta cho mỗi số $k$ trọng lượng $e^{tk}$ rồi cộng lại. Ta dùng chuỗi $1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots=e^x$ với $x=2e^t$:

$$\sum_{k\ge0}e^{tk}\cdot e^{-2}\frac{2^k}{k!}=e^{-2}\sum_{k\ge0}\frac{(2e^t)^k}{k!}=e^{-2}\,e^{2e^t}.$$

Đó chính là $e^{2(e^t-1)}$. Các móc áo tiến lại gần, vậy theo định lý, các phân phối cũng tiến lại gần. Giữa hai số nguyên không có chỗ nào nhảy, nên ta được phép hỏi ở đó, ví dụ ở một phần hai: "không quá một phần hai" nghĩa là không bán được cây nào. Bằng cách ấy ta tìm được từng xác suất một.

| Số kèn bán được | 0 | 1 | 2 | từ 3 trở lên |
|---|---:|---:|---:|---:|
| 10 khách | 0,107 | 0,268 | 0,302 | 0,322 |
| 100 khách | 0,133 | 0,271 | 0,273 | 0,323 |
| 1000 khách | 0,135 | 0,271 | 0,271 | 0,323 |
| giới hạn | 0,135 | 0,271 | 0,271 | 0,323 |

(Các chữ số cuối đã làm tròn.) Vậy chẳng cần biết chợ có bao nhiêu khách, miễn là khách đông: cứ 1000 ngày thì chừng 135 ngày không bán được cây kèn nào, tức là khoảng 7,4 ngày có một ngày. Ông quản chợ ghi con số ấy lên bảng giá, và chiếc thùng nặng được trả về nguyên vẹn. Ở chương 5, phân phối này đến từ công thức của từng cột. Lần này phân phối ấy đến từ những chiếc móc áo.

![Hình 5. Số kèn tuba bán được trong một ngày, khi có 10 khách, khi có 100 khách, và ở giới hạn.](figs/05-vi.svg)

## Một bưu kiện và một chiếc móc trống

Dưới đáy thùng còn hai thứ nữa. Thứ nhất là móc áo của một bưu kiện. Vào ngày thứ $n$, bưu kiện đến với xác suất $1/n$, và nếu đến thì nặng $n$ kilôgam. Còn không thì người đưa thư mang đến 0 kilôgam. Xác suất của số 0 là $1-\frac1n$, tức là 0,9 vào ngày thứ 10, 0,99 vào ngày thứ 100, và tiến tới 1. Các phân phối tiến tới phân phối của một người chẳng bao giờ nhận được gì. Thế còn các móc áo? Tại $t=1$, móc áo của ngày thứ $n$ là

$$1-\frac1n+\frac{e^n}n.$$

Ngày thứ 10, số này là 2203,5, và đến ngày thứ 20 đã hơn 24 triệu. Trong khi đó, móc áo của "luôn luôn 0" chỗ nào cũng bằng 1. Các phân phối tiến lại gần nhau mà các móc áo thì không, vì $e^{tx}$ gán một trọng lượng khổng lồ cho một bưu kiện hầu như chẳng bao giờ đến. Vậy định lý này có chiều. Từ các móc áo gần nhau, ta được kết luận rằng các phân phối gần nhau, còn chiều ngược lại thì không.

![Hình 6. Bưu kiện vào các ngày thứ 2, 5 và 10. Cột ở số 0 cao dần, còn bưu kiện đi mãi sang phải. Móc áo tại t = 1 chẳng chịu ổn định chút nào.](figs/06-vi.svg)

Thứ hai là một chiếc móc không treo gì cả. Chiếc móc này thuộc về một phân phối khá nề nếp, có trung bình 1,5 và phương sai 0,75, trong đó xác suất gặp một số lớn hơn $x$ là $1/x^3$, với mọi $x$ từ 1 trở lên. Xác suất ấy giảm nhanh, nhưng $e^{tx}$ tăng còn nhanh hơn, dù $t$ bé tí, vì hàm mũ thắng mọi lũy thừa của $x$. Cho nên trọng lượng trung bình là vô hạn với mọi $t$ lớn hơn 0. Phân phối ấy không có móc áo trên bất cứ khoảng nào quanh số 0, và định lý hôm nay không nói được gì về phân phối này. Ông quản chợ treo chiếc móc trống lên tường phòng làm việc, và đến truyện 11.6 ta sẽ cần tới.

## Con đường đã đi

![Hình 7. Đường đi từ hai chiếc thùng đến phân phối của những người mua hiếm hoi.](figs/07-vi.svg)

::: {.verse}
**Người đưa thư**

| Hôm nay hòm trống rỗng,
| Mai cũng chẳng thấy chi.
| Người đưa thư huýt sáo,
| Rồi lại đạp xe đi.
|
| Càng lâu càng hiếm gặp,
| Mà gặp thì nặng ghê:
| Bưu kiện to hơn cửa,
| Bốn người khiêng mới về.
|
| Ta nhìn ngày rỗng tuếch,
| Bảo: có gì mà cân.
| Móc áo thì cứ nhớ
| Bưu kiện đến một lần.
:::

Ta ra chợ vì ngọn đồi chứ đâu phải vì kèn tuba. Ngọn đồi cũng có một chiếc móc áo, chương 9 đã tính sẵn, mà lại rất ngắn: $e^{t^2/2}$. Thế là đường đã mở. Ta chỉ việc đem cân một tổng đã chuẩn hóa, của đồng xu, của vòng quay, của bất cứ thứ gì có móc áo, rồi xem khi số hạng thật nhiều thì ra cái gì. Nhưng vòng quay và đồng xu trông khác nhau đến thế. Vì sao cả hai lần đều phải ra $t^2/2$, và độ xiên của vòng quay biến đi đâu mất?

## Bí mật toán học

> **Định lý liên tục cho hàm sinh mômen.** Với biến ngẫu nhiên $X$, đặt $M_X(t)=\mathbb E\left[e^{tX}\right]$. Cho các biến ngẫu nhiên $Z,Z_1,Z_2,\dots$ và số $t_0>0$. Giả sử mọi hàm $M$ của chúng đều hữu hạn khi $|t|<t_0$, và
>
> $$M_{Z_n}(t)\to M_Z(t)\quad\text{với mọi }t\text{ thỏa mãn }|t|<t_0.$$
>
> Khi đó $Z_n$ hội tụ theo phân phối về $Z$. (Chứng minh ở quyển P3.)
>
> **Lũy thừa của số gần 1.** Nếu $c_n\to c$ thì $\left(1+\dfrac{c_n}n\right)^n\to e^c$.
>
> **Biến cố hiếm.** Nếu $S_n$ là số lần thành công trong $n$ phép thử độc lập, mỗi phép thử thành công với xác suất $\lambda/n$ (với $n\ge\lambda$), thì $S_n$ hội tụ theo phân phối về phân phối Poisson có trung bình $\lambda$.

Cách đọc các ký hiệu: $\mathbb E$ là kỳ vọng, tức là trung bình, và $M_X$ là móc áo của $X$. Chỉ số $n$ ở $Z_n$ chỉ là số thứ tự trong một dãy biến ngẫu nhiên, với ta đó là số các số hạng. $|t|<t_0$ là khoảng quanh số 0, nhỏ bao nhiêu cũng được, miễn là cùng một khoảng cho mọi $n$. $c_n$ là số $c$ còn được phép thay đổi theo $n$. Chữ Hy Lạp $\lambda$ (lam-đa) là một số dương cố định, với kèn tuba thì bằng 2.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Móc áo M(t) | Trung bình trọng lượng của mọi phần | Đưa cả một phân phối lên một đường cong |
| Ở số 0, mọi móc áo đều bằng 1 | Tất cả treo trên một chiếc đinh | So trên một khoảng quanh số 0, vì một chỗ thì chưa đủ |
| Móc áo gần nhau thì phân phối gần nhau | Trả phô mai cho chiếc thùng nhẹ | Tìm giới hạn mà không nhìn vào các cột |
| 1 + c/n lũy thừa n | Nhân mãi một số gần bằng 1 | Giới hạn của tích nhiều thừa số bằng nhau |
| Chỉ dùng được theo một chiều | Bưu kiện, và chiếc móc trống | Biết khi nào phải tìm dụng cụ khác |

## Thử nghĩ xem

1. Người ta nhân mọi con số trong chợ với 0. Móc áo của kết quả là gì, và móc áo ấy thuộc về phân phối nào?
2. Ta gieo một con xúc xắc 6 lần và mong được mặt sáu. Rồi ta quay 1000 lần một chiếc lồng có 1000 số và mong được số 1000. Xác suất để điều mong ước không lần nào thành là bao nhiêu trong mỗi trường hợp? Những xác suất như thế tiến tới số nào?
3. Móc áo của một dãy phân phối tiến dần tới hàm số $\frac12+\frac12e^t$. Khi $n$ lớn, các phân phối ấy trông ra sao?

::: {.answers}
**Lời giải.** 1. Trung bình của $e^{t\cdot0}=1$ là 1 với mọi $t$. Đó là móc áo của phân phối trong đó số 0 là chắc chắn. 2. $\left(1-\frac16\right)^6=0{,}335$ và $\left(1-\frac1{1000}\right)^{1000}=0{,}368$. Ở đây $c=-1$, và giới hạn là $e^{-1}=0{,}368$. 3. Giới hạn là móc áo của một đồng xu cân đối ghi hai số 0 và 1, vì mỗi trọng lượng $e^{0}=1$ và $e^t$ đều có xác suất 1/2. Theo định lý, các phân phối tiến tới phân phối ấy: khoảng một nửa xác suất dồn về số 0, nửa kia dồn về số 1.
:::

## Ghi chú lịch sử

**Một cái tên, hai đường cong.** Laplace là người đầu tiên dùng những hàm loại này cho xác suất, vào năm 1810. Cái tên "fonction caractéristique" (hàm đặc trưng) có trong cuốn sách về xác suất năm 1912 của Henri Poincaré, và ở đó tên này chỉ đúng đường cong mà ta gọi là móc áo. Về sau, cái tên chuyển sang một đường cong khác, đến truyện 11.6 ta sẽ cần. Tên "hàm sinh mômen" vào tiếng Anh năm 1929 qua một bài báo của R. A. Fisher, có lẽ ông đã thấy cụm từ tiếng Pháp trong bài của V. Romanovsky. Vài bài báo tiếng Anh thập niên 1930 vẫn dùng tên mới cho đường cong kia. Từ khoảng năm 1940, mỗi đường cong mới giữ yên tên của mình.

*Nguồn: J. Miller và những người khác, Earliest Known Uses of Some of the Words of Mathematics, mục "Characteristic function" và "Moment generating function", MacTutor, Đại học St Andrews.*

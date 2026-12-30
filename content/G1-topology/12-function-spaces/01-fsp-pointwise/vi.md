---
title: Thư viện không có lấy một cuốn sách
form: 2
quote: "Tôi có một nghìn một trăm bánh răng, một cái còi, một cái chuông, thế mà phải chung thẻ với cái đồ một bánh răng kia."
by: "Một cỗ máy lớn, đơn khiếu nại"
---

Chưa ai từng ngủ gật trên trang sách ở thư viện của ông Ascoli, vì ở đó không có lấy một cuốn sách. Trên các kệ là những cỗ máy bằng đồng, mỗi cỗ to cỡ cái ấm trà. Bên trái máy có một khe để bỏ con số vào, phía trên có tay quay, bên phải có ô cửa nhỏ hiện ra câu trả lời. Các thư viện khác đặt trên bàn một ngọn đèn đọc sách. Ở đây, bàn nào cũng có một bình dầu tra máy.

Ông thủ thư Ascoli đi dép nỉ, đội mũ, và cài trên băng mũ những tấm thẻ mục lục chưa kịp cất. Ông dẫn cô bé Alice và cậu bé Oliver đến một chiếc kệ rất dài. Trên kệ là một dãy máy nối nhau không bao giờ hết. Máy thứ nhất trả lại đúng con số vừa nhận. Máy thứ hai nhân số ấy với chính nó. Máy thứ ba viết số ấy ba lần rồi nhân cả ba lại, và cứ thế mãi: $x$, $x^2$, $x^3$.

Cỗ nào cũng chạy êm như ru. Đổi con số đưa vào một chút thì câu trả lời cũng chỉ đổi một chút. Máy nào không bao giờ nhảy cóc thì gọi là **liên tục**. Nhưng ở chỗ cả dãy đang tiến tới lại có một cái móc treo tấm biển, và cỗ máy ghi trên biển thì có một cú nhảy.

Vì sao một dãy toàn máy chạy êm lại dẫn tới một cỗ máy biết nhảy?

## Hai cỗ máy chung một tấm thẻ

Trước hết Oliver muốn biết ở một thư viện như thế này người ta tìm máy bằng cách nào. Ở kệ dưới cùng, cậu để ý thấy hai cỗ máy. Một cỗ chỉ có độc một bánh răng. Cỗ kia có một nghìn một trăm bánh răng, một cái còi và một cái chuông. Máy này cộng $1$ vào số của ta, nhân kết quả với chính kết quả ấy, trừ đi hai lần số ban đầu, trừ thêm $1$, rung chuông rồi mới chịu trả lời. Oliver chắc mẩm thẻ của hai cỗ máy này phải nằm ở hai đầu tủ mục lục.

Thế mà chúng chung một tấm thẻ. Đưa số $3$, máy nhỏ đáp ngay $9$, còn máy lớn đi từ $4$ lên $16$, xuống $10$, rồi về $9$. Đưa số nào vào cũng vậy, cả hai đều cho ra bình phương của số ấy. Ông Ascoli xếp máy theo câu trả lời, ngoài ra không xét gì khác. Toán học cũng làm đúng như thế: cỗ máy mà ta chỉ biết qua các câu trả lời gọi là một **hàm số**, và hai hàm số bằng nhau khi chúng trả lời giống nhau với mọi số đưa vào.

| Số đưa vào | Máy một bánh răng | Máy 1100 bánh răng có chuông | Máy nhân đôi |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 2 |
| 2 | 4 | 4 | 4 |
| 3 | 9 | 9 | 6 |

Máy nhân đôi cũng trả lời giống hai máy kia ở số $0$ và số $2$. Như vậy vẫn chưa đủ. Ở số $1$, máy ấy đáp khác, nên phải có thẻ riêng.

![Hình 1. Một cỗ máy của thư viện. Con số đi vào bên trái, câu trả lời hiện ra ở ô cửa bên phải. Muốn biết máy thuộc tấm thẻ nào, chỉ cần xét các câu trả lời.](figs/01-vi.svg)

::: {.verse}
**Mục lục của ông Ascoli**

| Máy kia nghìn bánh răng quay,
| Chuông rung, còi hú, khói bay mịt mù.
| Máy này một bánh lù khù,
| Đáp xong một tiếng, gật gù ngủ ngay.
|
| Thử hoài, thử suốt một ngày,
| Không chừa một số, loay hoay đã đời.
| Đáp đâu cũng khớp từng lời
| Thì hai cỗ máy xin mời chung tên.
:::

## Cả một cỗ máy thu lại thành một điểm

Giả sử có một thư viện chỉ cho phép đưa vào hai số là $1$ và $2$. Khi ấy hai câu trả lời đã kể hết mọi chuyện về một cỗ máy. Máy bình phương là cặp $(1;4)$, máy nhân đôi là cặp $(2;4)$. Mà một cặp số thì chính là một điểm trên mặt phẳng. Alice bèn vẽ hai trục, một trục cho câu trả lời ở số $1$, một trục cho câu trả lời ở số $2$, và mỗi cỗ máy biến thành một chấm.

![Hình 2. Bên trái, mỗi máy được vẽ bằng hai câu trả lời ở số 1 và số 2. Bên phải, cả một cỗ máy chỉ còn là một điểm.](figs/02-vi.svg)

Nếu có ba số để đưa vào, mỗi máy là một điểm trong không gian. Nếu được đưa vào mọi số từ $0$ đến $1$, mỗi máy vẫn chỉ là một điểm, nhưng trong không gian ấy, cứ mỗi số đưa vào lại thêm một chiều, và chẳng ai vẽ nổi. Gọi $X$ là tập các số đưa vào, $Y$ là tập các câu trả lời có thể có. Tập mọi hàm số từ $X$ đến $Y$ được viết là $Y^X$. Ký hiệu này trông như một lũy thừa là có lý do: nếu có ba số đưa vào, và ở mỗi số máy có hai cách trả lời, thì có đúng $2^3=8$ hàm số. Trong đó, những hàm số liên tục họp thành một tập có tên riêng là $C(X,Y)$.

Ở Topolia, một tập hợp trở thành một vùng đất khi ta nói rõ đâu là các lân cận của nó. Alice bèn hỏi: hai cỗ máy ở gần nhau nghĩa là thế nào?

## Tờ phiếu nào cũng có dòng cuối

Thẻ mục lục là của riêng từng cỗ máy. Muốn nói chuyện gần nhau, ông Ascoli dùng một loại giấy khác: ông rút trong túi ra một tờ phiếu trắng, dài. Ông ghi vài số đưa vào, bên cạnh mỗi số là một ô cửa mà câu trả lời phải lọt qua: ở $0{,}2$ câu trả lời phải gần $0{,}75$, ở $0{,}45$ phải gần $0{,}3$, ở $0{,}8$ phải gần $0{,}6$. Mọi cỗ máy qua được các phép thử ấy họp thành một lân cận. Còn ở những số khác, máy muốn làm gì thì làm.

![Hình 3. Một tờ phiếu có ba phép thử. Cỗ máy hiền màu xanh và cỗ máy quậy màu cam đều qua, nên tờ phiếu này không phân biệt được hai máy.](figs/03-vi.svg)

Phiếu muốn dài bao nhiêu cũng được, nhưng phải có dòng cuối, nghĩa là chỉ có hữu hạn phép thử. Tô pô của một vùng đất là bảng kê mọi lân cận của nó. Tô pô trên $Y^X$ sinh ra từ những tờ phiếu như thế gọi là **tô pô hội tụ điểm**. Ta đã gặp nó ở Chương 9 dưới một cái tên khác. Ở đó, một điểm của không gian tích là một cách chọn quà, mỗi phòng trong cung điện chọn một món, và một lân cận chỉ ra lệnh cho hữu hạn căn phòng. Một hàm số thì chọn một câu trả lời cho mỗi số đưa vào. Mỗi số đưa vào là một căn phòng, và tô pô này chính là tô pô tích.

Vì sao ông Ascoli không cho viết phiếu có vô hạn phép thử? Oliver viết thử một tờ: "Với mọi số $x$ lớn hơn $0$, câu trả lời phải nhỏ hơn $x^2$." Cỗ máy lúc nào cũng đáp $0$ thì qua được. Bây giờ hãy xét dãy máy $x$, $\frac x2$, $\frac x3$, vân vân. Ai nhìn cũng bảo dãy này hạ dần xuống máy $0$. Nhưng thử lấy máy số $5$, là máy đem chia cho $5$, rồi đưa vào số $\frac15$. Vì ở đây $x$ là $\frac15$, tờ phiếu đòi một câu trả lời nhỏ hơn $\frac15\cdot\frac15=\frac1{25}$. Máy lấy $\frac15$ chia cho $5$ và đáp đúng $\frac1{25}$, không nhỏ hơn. Thế là trượt. Máy số $6$ trượt ở số $\frac16$, máy số $100$ trượt ở số $\frac1{100}$, máy nào trong dãy cũng trượt ở một chỗ nào đó. Theo tờ phiếu này, cả dãy chẳng bao giờ tới gần được máy $0$. Phiếu có dòng cuối thì đòi hỏi ít hơn, nhờ vậy một dãy máy mới có thể qua được.

## Mỗi số chờ đến lượt của mình

Oliver trở lại chiếc kệ dài và lần lượt đưa số vào từng máy. Cậu quay đến mỏi nhừ cả tay.

| Máy | $x=0{,}5$ | $x=0{,}9$ | $x=0{,}99$ | $x=1$ |
|---|---:|---:|---:|---:|
| $x$ | 0,500 | 0,900 | 0,990 | 1,000 |
| $x^2$ | 0,250 | 0,810 | 0,980 | 1,000 |
| $x^{10}$ | 0,001 | 0,349 | 0,904 | 1,000 |
| $x^{100}$ | 0,000 | 0,000 | 0,366 | 1,000 |
| $x^{1000}$ | 0,000 | 0,000 | 0,000 | 1,000 |

Ở ba cột đầu, câu trả lời hạ dần về $0$. (Bảng chỉ ghi ba chữ số sau dấu phẩy. Thật ra không câu trả lời nào bằng đúng $0$.) Cột cuối thì đứng im, vì $1$ nhân với $1$ bao nhiêu lần cũng vẫn là $1$. Thế là ta viết được tấm biển treo ở cái móc cuối kệ: máy này đáp $0$ với mọi số nhỏ hơn $1$, và đáp $1$ với số $1$.

![Hình 4. Vài cỗ máy trong dãy. Ở mọi số nhỏ hơn 1 các đường cong đều hạ xuống, nhưng đường nào cũng kết thúc ở cùng một góc.](figs/04-vi.svg)

![Hình 5. Cỗ máy ghi trên tấm biển. Vòng tròn rỗng cho biết ở số 1 máy không đáp 0. Ở đó máy đáp 1.](figs/05-vi.svg)

Một dãy hàm số $f_1$, $f_2$, $f_3$, vân vân, được gọi là **hội tụ điểm** đến $f$ nếu với từng số $x$ một, dãy số $f_1(x)$, $f_2(x)$, $f_3(x)$ và các số tiếp theo tiến đến $f(x)$. Đó cũng chính là hội tụ theo những tờ phiếu của ông Ascoli. Lấy một tờ phiếu bất kỳ mà $f$ qua được. Với mỗi phép thử trên đó, từ một máy nào đó trở đi máy nào cũng qua. Số phép thử là hữu hạn, nên trong các mốc ấy có một mốc xa nhất, và từ mốc đó trở đi máy nào cũng qua cả tờ phiếu.

Có điều, mỗi số bắt ta chờ lâu mau rất khác nhau. Alice đếm xem phải đi qua bao nhiêu máy thì câu trả lời mới xuống dưới $\frac1{100}$.

![Hình 6. Mỗi số phải chờ bao lâu thì câu trả lời mới nhỏ hơn một phần trăm. Thanh cuối phải vẽ ngắt quãng, vì nó dài gấp mười lần thanh ngay trên.](figs/06-vi.svg)

Số $0{,}5$ chỉ chờ đến máy thứ $7$ là vừa lòng. Số $0{,}9$ chờ đến máy thứ $44$, số $0{,}99$ đến máy thứ $459$, còn số $0{,}999$ đến tận máy thứ $4603$. Càng sát $1$ càng phải chờ lâu, và không có thời gian chờ nào là lâu nhất: máy số $n$ đáp $1$ ở số $1$ mà không hề nhảy, nên những số đủ sát $1$ vẫn còn nhận câu trả lời lớn hơn $\frac1{100}$. Cú nhảy lọt vào chính theo lối này. Máy nào cũng có một đoạn rất dốc nhưng vẫn êm, đi từ thấp lên cao. Ở những máy sau, đoạn dốc bị ép vào một dải ngày càng hẹp sát bên số $1$. Đến giới hạn thì chẳng còn dải nào để dốc nữa.

Như vậy, giới hạn theo từng điểm của những hàm số liên tục có thể không liên tục. Một phần của vùng đất gọi là đóng nếu không có giới hạn nào của các thành viên lại nằm ở ngoài phần ấy. Các hàm số liên tục là một phần của $Y^X$, và phần này không đóng: một dãy máy ở trong $C(X,Y)$ có thể đi lạc ra ngoài.

## Điều mà tờ phiếu không nhìn thấy

Chuyện còn tệ hơn thế. Oliver nghĩ ra cỗ máy hay giật mình nhất mà cậu tưởng tượng nổi. Gặp phân số, máy đáp $1$. Gặp số nào không phải phân số, máy đáp $0$. Chẳng hạn $\sqrt2$, đọc là căn bậc hai của $2$, là số mà nhân với chính nó thì được $2$. Số ấy không phải phân số, một nửa hay một phần năm của nó cũng vậy. Giữa hai số bất kỳ luôn có số thuộc cả hai loại. Các phân số có mẫu lớn đứng sát nhau đến đâu cũng được, còn đem một phân số cộng thêm một mẩu $\sqrt2$ bé tí thì nó hết là phân số. Vì thế cỗ máy này nhảy ở khắp nơi.

"Con này thì cháu tóm được," cậu nói rồi viết một tờ phiếu có năm phép thử.

![Hình 7. Năm phép thử lấy từ cỗ máy biết nhận ra phân số. Một cỗ máy liên tục, vẽ bằng đường gấp khúc qua năm điểm, vượt qua cả năm.](figs/07-vi.svg)

Alice nối năm điểm bằng những đoạn thẳng, thế là cô có một cỗ máy liên tục qua được cả tờ phiếu. Với một trăm phép thử, cô chỉ phải vẽ lâu hơn. Nghĩa là trong mọi lân cận của một hàm số bất kỳ từ $[0;1]$ đến tập số thực, dù hàm số ấy có quậy đến đâu, luôn có một hàm số liên tục. Một tập lọt được vào mọi lân cận như thế gọi là **trù mật**. Tờ phiếu chỉ biết vài điểm của đồ thị, còn ở giữa các điểm ấy thì chẳng biết gì.

Người làm bản đồ thời tiết ngày nào cũng gặp chuyện này. Họ so bản đồ nhiệt độ với nhiệt kế của một số hữu hạn trạm đo. Bản đồ khớp với mọi trạm thì ta biết được đôi điều về chỗ đặt trạm. Còn thung lũng nằm giữa hai trạm nóng hay lạnh, chưa trạm nào nói cả.

## Con đường đã đi

![Hình 8. Từ một cỗ máy đến một giới hạn có cú nhảy.](figs/08-vi.svg)

Ông Ascoli lau dầu máy dính trên tay Oliver, rồi treo lên chiếc kệ dài một tấm biển nhỏ, để người khách sau đỡ phải quay nhiều như cậu.

::: {.verse}
**Tấm biển trên kệ**

| Nửa thì bảy máy là rồi,
| Chín phần mười phải đứng ngồi bốn tư.
| Càng gần, chân bước lừ đừ,
| Qua nghìn cỗ máy vẫn như chưa về.
|
| Một thì đứng mãi bên lề,
| Bảo bao nhiêu bận, không hề bước đi.
| Cho nên giới hạn có khi
| Đang êm bỗng nhảy, tại vì chờ lâu.
|
| Phiếu kia chỉ hỏi vài câu,
| Máy nào quậy giữa, biết đâu mà ngờ.
:::

Oliver đọc tấm biển hai lần. Cậu nghĩ bụng: một dãy máy đàng hoàng thì không nên để mỗi số chờ theo giờ riêng của mình. Nếu bắt tất cả các số dùng chung một giờ hẹn, ta sẽ được gì?

## Bí mật toán học

> **Định nghĩa.** Cho tập $X$ và không gian $Y$. $Y^X$ là tập mọi hàm số $f\colon X\to Y$. Nếu $X$ cũng là không gian tô pô, $C(X,Y)$ là tập các hàm số liên tục trong đó.
>
> Với $x\in X$ và tập mở $U\subseteq Y$, đặt $S(x,U)=\{f : f(x)\in U\}$. **Tô pô hội tụ điểm** nhận các tập $S(x,U)$ làm tiền cơ sở. Các tập mở cơ sở của nó là các giao hữu hạn $S(x_1,U_1)\cap\dots\cap S(x_k,U_k)$. Đó là tô pô tích trên $Y^X=\prod_{x\in X}Y$.
>
> **Mệnh đề.** Một dãy, hay một lưới, $f_i$ hội tụ đến $f$ trong tô pô này khi và chỉ khi $f_i(x)\to f(x)$ với mỗi $x\in X$.
>
> **Ví dụ.** Trên $[0;1]$, các hàm số $f_n(x)=x^n$ hội tụ điểm đến $f$ với $f(x)=0$ khi $x<1$ và $f(1)=1$. Vậy $C([0;1],\mathbb R)$ không đóng trong $\mathbb R^{[0;1]}$. Bao đóng của nó là toàn bộ $\mathbb R^{[0;1]}$.

Cách đọc các ký hiệu: tập mở là tập làm lân cận cho mọi điểm của chính nó. $S(x,U)$ là tờ phiếu chỉ có một phép thử, "câu trả lời ở $x$ nằm trong $U$". Dấu $\cap$ ghép nhiều phép thử vào một tờ phiếu. Tiền cơ sở là kho phép thử lẻ, từ đó người ta soạn ra mọi tờ phiếu. Bao đóng của một tập gồm tập ấy cùng mọi giới hạn của nó, kể cả giới hạn của các lưới. Dấu $\prod$ là tích của Chương 9, ở đây có một thừa số $Y$ cho mỗi số đưa vào. Lưới là một kiểu dãy có thể dài hơn và rẽ nhánh nhiều hơn dãy đánh số $1,2,3$ (Chương 8).

Có một chỗ dễ sa bẫy. Lân cận nào của cỗ máy biết nhận ra phân số cũng chứa hàm số liên tục, nên có một lưới các hàm số liên tục hội tụ đến nó. Nhưng không có dãy hàm số liên tục nào làm được như vậy. Điều này suy ra từ một định lý của Baire, và ta không chứng minh ở đây. Nó cho thấy trong không gian này chỉ dùng dãy thôi thì chưa đủ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hàm số | Hai máy trả lời giống nhau thì chung một tấm thẻ | Biết khi nào hai hàm số bằng nhau |
| Hàm số là một điểm | Một chấm có tọa độ là các câu trả lời | Nói được chuyện hai hàm số ở gần nhau |
| Tô pô hội tụ điểm | Tờ phiếu nào cũng có dòng cuối | Thử ở hữu hạn số |
| Hội tụ điểm | Mỗi số chờ theo giờ riêng | Kiểu giới hạn yếu nhất trong chương này |
| Giới hạn có cú nhảy | Mọi đường cong của dãy kết thúc ở một góc | Thấy rằng tính liên tục có thể bị mất |
| Trù mật | Đường gấp khúc qua năm điểm | Biết tờ phiếu không nhìn thấy gì |

## Thử nghĩ xem

1. Oliver không cho đưa số $1$ vào nữa, nên các máy $x^n$ chỉ nhận những số từ $0$ đến sát $1$ mà không chạm $1$. Bây giờ giới hạn theo từng điểm có liên tục không?
2. Một tờ phiếu có một triệu phép thử, đều ở những số nhỏ hơn $1$. Trong dãy có máy $x^n$ nào qua được phép thử "câu trả lời nhỏ hơn $\frac1{100}$" ở cả một triệu số ấy không?
3. Xét một thư viện chỉ có hữu hạn số được đưa vào, số nào cũng cách xa các số khác, còn câu trả lời là số thực. Một dãy máy liên tục có thể có giới hạn theo từng điểm mà không liên tục hay không?

::: {.answers}
**Lời giải.** 1. Có. Giới hạn đáp $0$ ở mọi số còn lại, và hàm hằng thì liên tục. Những số sát $1$ vẫn phải chờ lâu như cũ, nên chỉ nhìn giới hạn thì chưa biết cả dãy đã tiến tới đó ra sao. 2. Có. Mỗi số trong một triệu số ấy có mốc chờ riêng, và trong một triệu mốc luôn có mốc xa nhất. Còn xét mọi số nhỏ hơn $1$ cùng một lúc thì không có mốc xa nhất. 3. Không. Quanh một số đứng riêng lẻ không có số nào khác, nên chẳng có chỗ nào để nhảy. Mọi hàm số trên thư viện ấy đều liên tục.
:::

## Ghi chú lịch sử

**Cậu bé hỏi hàm số nào là giới hạn.** René Baire là con một người thợ may, năm mười hai tuổi được học bổng để đi học. Trong phần thi vấn đáp của kỳ thi tuyển giáo viên, ông được hỏi về tính liên tục của một hàm số, và ban giám khảo chê câu trả lời vì nó không dựa vào định nghĩa. Khi làm thầy giáo trẻ ở trường trung học Bar-le-Duc, xa các trường đại học, ông nghiên cứu về giới hạn. Ông tìm ra điều kiện để một hàm số là giới hạn của một dãy hàm số liên tục. Luận án của ông về các hàm số không liên tục được bảo vệ ngày 24 tháng 3 năm 1899. Cỗ máy hay giật mình của Oliver không thỏa điều kiện mà Baire tìm ra.

*Nguồn: J. J. O'Connor và E. F. Robertson, "René-Louis Baire", MacTutor History of Mathematics Archive.*

**Một hàm số không cần công thức.** Có thời nhiều người coi hàm số là một công thức. Năm 1829, trong một bài báo về chuỗi Fourier, Dirichlet đưa ra một hàm số nhận một giá trị ở các số hữu tỉ, tức là các phân số, và nhận một giá trị khác ở mọi số còn lại. Hàm số ấy không liên tục tại điểm nào cả. Không có tay quay hay đường cong nào đi kèm với nó. Chỉ có một quy tắc cho câu trả lời ứng với mỗi số đưa vào, và ông Ascoli cũng chỉ ghi lên thẻ đúng từng ấy thôi.

*Nguồn: P. G. Lejeune Dirichlet, "Sur la convergence des séries trigonométriques", Journal für die reine und angewandte Mathematik, 1829 (arXiv:0806.1294); J. J. O'Connor và E. F. Robertson, "The function concept", MacTutor History of Mathematics Archive.*

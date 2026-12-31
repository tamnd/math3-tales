---
title: Nó có trở lại không?
form: 2
quote: "Lần nào tôi cũng về nhà. Chỉ xin đừng bắt tôi nói là khi nào."
by: "Một con bồ câu đưa thư, nói về nghề của mình"
---

Con bướm đêm đã rời ngọn đèn cạnh cửa tháp và đang ở ngọn đèn kế bên. Cô bé đứng dưới ngọn đèn đầu tiên, nắm tay anh trai, và nhất định không đi ngủ khi con bướm chưa trở lại.

Về bên trái, con phố chạy theo sông ra khỏi thành phố. Về bên phải, nó đi qua những ngôi nhà cuối cùng rồi vào rừng. Ở đó chưa ai nhìn thấy chỗ kết thúc của nó, cả hai bên đều thế.

Alice ngắm con bướm vài phút rồi viết ra một giả định. Con bướm nghỉ ở mỗi ngọn đèn chừng một hơi thở. Rồi nó bay sang một trong hai ngọn đèn kề bên, mỗi bên với xác suất $\frac12$, bất kể trước đó nó đã bay thế nào.

![Hình 1. Con bướm đang ở cách nhà một ngọn đèn. Nó có trở lại không?](figs/01-vi.svg)

Người anh tin chắc nó sẽ trở lại, vì nó chẳng có lý do gì để bay đi. Oliver bảo rằng nó cũng chẳng có lý do gì để trở lại. Bạn hãy đoán trước khi đọc tiếp: việc trở lại là chắc chắn, hay chỉ có nhiều khả năng?

## Ô cửa sổ ở ngọn đèn số 4

Một con phố không có điểm cuối thì khó nghĩ, nên Alice cho nó một điểm cuối. "Giả sử ở ngọn đèn số 4 có một ô cửa sổ để mở," cô nói, "con bướm nào tới đó thì bay vào và ở lại luôn."

Ngọn đèn của chúng ta mang số 0, còn con bướm đang ở ngọn đèn số 1. Xác suất để nó tới ô cửa sổ trước khi về nhà là bao nhiêu? Cách làm vẫn là cách đã dùng cho bàn cờ có cái bánh. Mỗi ngọn đèn có một số, và sau một lần bay thì con bướm ở ngọn đèn bên này hoặc bên kia, mỗi bên với xác suất $\frac12$. Vậy số của một ngọn đèn là trung bình của hai số kề nó. Ở nhà, số ấy là $0$. Ở cửa sổ, số ấy là $1$.

Nếu mỗi số nằm chính giữa hai số kề nó thì mọi bước từ đèn này sang đèn kia đều bằng nhau. Bốn bước bằng nhau đi từ $0$ đến $1$:

| Ngọn đèn | 0 | 1 | 2 | 3 | 4 |
|---|:---:|:---:|:---:|:---:|:---:|
| xác suất tới cửa sổ trước khi về nhà | 0 | 1/4 | 1/2 | 3/4 | 1 |

Từ ngọn đèn số 1, xác suất là $\frac14$. Nếu cửa sổ ở ngọn đèn số 10 thì là $\frac1{10}$, ở ngọn đèn số 100 thì là $\frac1{100}$. Người chơi có ít khuy áo ở truyện 2.4 cũng gặp đúng những con số này.

![Hình 2. Những bước bằng nhau từ 0 đến 1. Từ ngọn đèn số 1, xác suất tới cửa sổ ở ngọn đèn số 4 trước là 1/4.](figs/02-vi.svg)

Con bướm có thể cứ bay đi bay lại mãi giữa nhà và cửa sổ không? Khi cửa sổ ở ngọn đèn số 4 thì từ mỗi ngọn đèn ở giữa, ba lần bay liền về phía nhà là đủ. Một chuỗi như thế có xác suất $\frac18$. Cứ mỗi nhóm ba lần bay mới, con bướm lại có cơ hội ấy. Vậy sau nhiều nhóm, xác suất nó vẫn còn ở giữa không quá $\frac78\cdot\frac78\cdot\frac78\cdots$, và tích này tiến tới $0$. Khi cửa sổ ở ngọn đèn số 100 thì ta lấy các nhóm 99 lần bay. Xác suất của một chuỗi như thế bé tí, nhưng nó khác $0$, thế là đủ.

Bây giờ ta bỏ ô cửa sổ đi. Một con bướm không bao giờ về nhà thì phải có lúc bay qua ngọn đèn số 100, trừ những trường hợp có tổng xác suất $0$. Vậy xác suất để nó không bao giờ về nhà không quá $\frac1{100}$. Nó cũng phải bay qua ngọn đèn số 1000, nên xác suất ấy không quá $\frac1{1000}$. Cứ thế mà tiếp tục. Trong các số không âm, chỉ có một số nằm dưới tất cả những số này, đó là $0$.

Vậy con bướm chắc chắn trở lại: xác suất là $1$. Từ ngọn đèn ở phía bên kia thì cũng thế, như nhìn trong gương. Một nơi mà cuộc đi trở lại với xác suất $1$ gọi là nơi **hồi quy**.

## Chắc chắn, nhưng bao giờ?

"Vậy em đợi ở đây," cô bé nói.

May mà Alice đã hỏi cả thời gian. Gọi $k$ là số lần bay trung bình cho đến khi con bướm về nhà hoặc tới cửa sổ. Ở hai đầu, $k$ bằng $0$. Ở giữa, $k$ nhiều hơn trung bình của hai số kề bên đúng một lần bay. Khi cửa sổ ở ngọn đèn số 4 thì các số $3,4,3$ vừa khớp, vì $3=1+\frac12\cdot0+\frac12\cdot4$ và $4=1+\frac12\cdot3+\frac12\cdot3$. Khi cửa sổ ở ngọn đèn số $N$ thì số của ngọn đèn thứ $i$ là $i\cdot(N-i)$, và ở ngọn đèn số 1 nó bằng $N-1$.

Khi không có cửa sổ, con bướm phải bay ít nhất cũng lâu như thế. Vậy thời gian trung bình cho đến khi nó về nhà ít nhất là $9$, ít nhất là $99$, ít nhất là $999$. Nó lớn hơn mọi con số. Con bướm chắc chắn trở lại, mà thời gian chờ trung bình lại là vô hạn!

Sao hai điều ấy có thể cùng đúng? Alice cho quy tắc chạy từng lần bay một, như ở truyện 12.2, và hễ con bướm nào về đến nhà thì cô cho nó ra khỏi cuộc tính:

| Số lần bay kể từ lúc rời nhà | 2 | 10 | 100 | 1000 | 10000 |
|---|:---:|:---:|:---:|:---:|:---:|
| xác suất chưa về lần nào | 0,500 | 0,246 | 0,080 | 0,025 | 0,008 |

Dòng cuối đúng là tiến về $0$. Nhưng muốn giảm từ $0{,}080$ xuống $0{,}008$ thì phải bay nhiều gấp một trăm lần. Trong một nghìn con bướm, khoảng 25 con vẫn chưa về sau một nghìn lần bay. Mấy con ít ỏi này đi lâu đến nỗi chúng đẩy số trung bình lên cao hơn mọi con số.

Oliver thấy khó tin quá nên muốn tự mình thử. Cậu cầm một đồng xu và xuất phát từ ngọn đèn của chúng ta. Mặt ngửa thì đi về phía sông, mặt sấp thì đi về phía rừng, mỗi lần tung đi một ngọn đèn. Bà Murloda đã hẹn tám giờ có món súp, ở ngay dưới chân tháp.

![Hình 3. Một cuộc đi 200 lần tung trên giấy. Nó về nhà bảy lần, lần cuối là sau 134 lần tung.](figs/03-vi.svg)

## Đếm số lần ghé nhà

Người anh muốn biết nếu con bướm còn được bay ngang thì sao. Trong khu phố cổ, các con phố cắt nhau. Hãy nghĩ đến một mạng lưới phố dài vô tận, ở mỗi ngã tư có một ngọn đèn. Từ mỗi ngọn đèn có bốn hướng, mỗi hướng có xác suất $\frac14$. Ở đây có nhiều chỗ để lạc hơn hẳn.

Ô cửa sổ ở một ngọn đèn không giúp được gì nữa, vì con bướm có thể bay vòng qua. Alice cần một phép thử khác, và cô tìm ra nó bằng cách đếm số lần ghé nhà. Giả sử xác suất trở lại là $\frac13$. Gọi $r$ là số lần trở lại trung bình. Với xác suất $\frac13$ có lần trở lại thứ nhất, rồi mọi thứ bắt đầu lại từ đầu và trung bình còn thêm $r$ lần nữa. Vậy $r=\frac13(1+r)$, suy ra $r=\frac12$. Với mỗi xác suất $f$ nhỏ hơn $1$, cũng làm như vậy ta được $r=\frac{f}{1-f}$, một số hữu hạn. Còn nếu việc trở lại là chắc chắn thì lần nào cũng còn một lần sau nữa, và số lần trở lại là vô hạn.

Vậy chỉ cần biết số lần trở lại trung bình. Mà đó là một tổng: ta cộng xác suất đang ở nhà sau 1 lần bay, sau 2 lần, sau 3 lần, và cứ thế.

Trên con phố, các xác suất ấy là $\frac12$ sau hai lần bay, $\frac6{16}$ sau bốn lần và $\frac{20}{64}$ sau sáu lần. Vì trong 16 cách bay bốn lần có 6 cách kết thúc ở nhà, và trong 64 cách bay sáu lần có 20 cách. Sau một số lẻ lần bay thì con bướm không bao giờ ở nhà.

Với mạng lưới phố, cô để cho hai đồng xu quyết định:

| Đồng xu thứ nhất | Đồng xu thứ hai | Hướng bay |
|---|---|---|
| ngửa | ngửa | đông |
| sấp | sấp | tây |
| ngửa | sấp | bắc |
| sấp | ngửa | nam |

Mỗi hướng có xác suất $\frac14$, đúng như yêu cầu. Khi nào thì con bướm ở nhà? Số lần bay về đông phải bằng số lần bay về tây, và số lần về bắc phải bằng số lần về nam. Khi đó đồng xu thứ nhất đã ra ngửa (đông hoặc bắc) đúng bằng số lần ra sấp (tây hoặc nam), và đồng xu thứ hai cũng thế. Ngược lại, giả sử cả hai đồng xu đều cân bằng. Khi ấy đông cộng bắc bằng tây cộng nam, và đông cộng nam bằng tây cộng bắc. Cộng hai điều này lại thì đông phải bằng tây, vậy bắc cũng bằng nam. Mỗi đồng xu, nếu xét riêng, là một con bướm trên một con phố! Mà hai đồng xu chẳng biết gì về nhau, nên các xác suất được nhân với nhau:

$$\tfrac12\cdot\tfrac12=\tfrac14,\qquad\tfrac38\cdot\tfrac38=\tfrac9{64},\qquad\tfrac5{16}\cdot\tfrac5{16}=\tfrac{25}{256}$$

Những số này không bao giờ nhỏ hơn $\frac14,\frac18,\frac1{12},\frac1{16}$ và cứ thế. Cuốn giáo trình có chứng minh điều đó. Mà tổng $\frac14\left(1+\frac12+\frac13+\frac14+\cdots\right)$ thì không có giới hạn trên: $\frac13+\frac14$ lớn hơn $\frac12$, bốn số hạng tiếp theo cộng lại lớn hơn $\frac12$, rồi tám số hạng tiếp nữa, mãi mãi. Vậy số lần trở lại trung bình là vô hạn, và trên mạng lưới phố con bướm cũng chắc chắn trở lại.

![Hình 4. Bốn hướng trên mạng lưới phố, sáu hướng trong không gian.](figs/04-vi.svg)

## Thêm một chiều nữa

"Nhưng nó còn bay lên được mà," cô bé nói. "Bay xuống nữa."

Thế là có sáu hướng, mỗi hướng có xác suất $\frac16$, và phía trên cũng như phía dưới mỗi ngọn đèn lại có một ngọn đèn. Việc trở lại còn chắc chắn không? Bạn hãy đoán lần nữa. Alice tính số lần trở lại trung bình cho cả ba con bướm:

| Số lần bay | 10 | 100 | 1000 | 10000 |
|---|:---:|:---:|:---:|:---:|
| con phố | 1,71 | 7,04 | 24,25 | 78,79 |
| mạng lưới phố | 0,62 | 1,32 | 2,05 | 2,78 |
| không gian | 0,32 | 0,45 | 0,50 | 0,51 |

Dòng đầu chạy vọt lên. Dòng thứ hai mỗi khi số lần bay nhiều gấp mười thì lại thêm khoảng $0{,}7$. Dòng thứ ba gần như đứng yên. Một cái bảng có chỗ kết thúc thì không chứng minh được điều này. Nhưng năm 1921 George Pólya đã chứng minh rằng trong không gian tổng ấy là hữu hạn, và cuốn giáo trình có phác lại lý do.

![Hình 5. Số lần trở lại trung bình. Trên trục ngang, mỗi vạch ứng với số lần bay nhiều gấp mười vạch trước.](figs/05-vi.svg)

Trong không gian, tổng ấy dừng ở khoảng $0{,}516$. Giá trị này ta tạm tin mà không chứng minh. Từ $\frac f{1-f}=0{,}516$ ta được $f\approx0{,}34$. Vậy cứ ba con bướm thì khoảng hai con không bao giờ trở lại. Một nơi mà việc trở lại không chắc chắn gọi là nơi **không hồi quy**.

::: {.verse}
**Ba con bướm**

| Bướm đầu bay dọc phố dài,
| đi lâu mấy cũng có ngày về đây.
| Bướm hai lưới phố đêm nay,
| về nhà chậm lắm, nhưng bay cũng về.
|
| Bướm ba lên xuống tứ bề,
| ba con thì đã hai thề đi luôn.
| Đèn ta để sáng đêm buông,
| biết đâu nó vẫn trong sương tìm về.
:::

## Con đường đã đi

![Hình 6. Từ con phố có điểm cuối đến cách đếm số lần ghé nhà.](figs/06-vi.svg)

Tám giờ kém năm, Oliver đi dọc phố về, hai tay đút túi, và dừng dưới ngọn đèn của chúng ta. Cậu coi chính mình là một chứng minh.

"Một lần trở lại chẳng chứng minh được gì," Alice nói, "mà thiếu mất một Oliver thì cũng chẳng chứng minh được gì." Rồi cô hỏi về bốn ngọn đèn cuối. Cậu thú nhận rằng ở đó cậu không nhìn đồng xu nữa. Súp đã chín rồi còn gì.

::: {.verse}
**Đồng xu của Oliver**

| Xu rằng sang trái, tôi sang,
| xu rằng sang phải, tôi quàng lại ngay.
| Xu nào biết tối hôm nay
| có nồi súp nóng khói bay đợi mình.
|
| Bốn đèn cuối phố lặng thinh,
| đồng xu trong túi, một mình chân đi.
| Bướm bay chẳng hẹn điều gì,
| bụng tôi đã hẹn, chậm thì nguội canh.
:::

Lúc họ ngước lên, có một con bướm đêm đang đậu trên ngọn đèn đầu tiên. Không ai nói được nó có phải là con lúc nãy không. Cô bé thì tin chắc là phải, và chịu để anh bế về ngủ.

![Hình 7. Ngọn đèn đầu tiên lúc tám giờ.](figs/07-vi.svg)

Alice vẫn còn nghĩ về con cọp. Nó chỉ có năm nơi, và từ nơi nào nó cũng tới được mọi nơi khác. Trung bình hai đêm rưỡi nó lại ở khu vườn, còn với con bướm thì không có con số nào như thế. Với con bướm, xác suất đang ở nhà giảm dần về $0$ theo thời gian. Với con cọp, xác suất ở khu vườn đã dừng lại gần $0{,}4$. Liệu có những trọng lượng cho năm nơi, đêm này sang đêm khác vẫn y nguyên? Bà Murloda cất cái nồi rồi nhìn lên trời. Bà bảo ngày mai trời mưa, và bà có bốn mươi hạt đậu.

## Bí mật toán học

> Một trạng thái $i$ của xích là **hồi quy** nếu xích xuất phát từ $i$ sẽ trở lại $i$ với xác suất $1$. Nó là **không hồi quy** nếu xác suất ấy, ký hiệu $f_i$, nhỏ hơn $1$.
>
> **Phép thử bằng số lần ghé.** Trạng thái $i$ là hồi quy khi và chỉ khi
>
> $$\sum_{n=1}^{\infty}P^n(i,i)=\infty.$$
>
> Nếu $i$ không hồi quy thì tổng này bằng $\frac{f_i}{1-f_i}$, tức là số lần trở lại trung bình.
>
> Trong một lớp, hoặc mọi trạng thái đều hồi quy, hoặc mọi trạng thái đều không hồi quy. Một lớp không đóng thì không hồi quy. Một lớp đóng và hữu hạn thì hồi quy.
>
> **Định lý Pólya.** Cuộc đi sang mỗi điểm kề bên với xác suất như nhau là hồi quy trên con phố và trên mạng lưới phố, còn trong không gian thì không hồi quy.
>
> Một trạng thái hồi quy là **hồi quy dương** nếu thời gian trở lại trung bình là hữu hạn, và là **hồi quy không** nếu số trung bình ấy là vô hạn.

Cách đọc các ký hiệu: $P^n(i,i)$ là xác suất lại ở $i$ sau $n$ bước, có thể không phải lần đầu. $f_i$ là xác suất có ít nhất một lần trở lại, vào bất cứ lúc nào. Tổng được cộng qua mọi số bước, và $=\infty$ nghĩa là nó lớn dần, vượt qua mọi con số.

Tổng ấy là số lần trở lại trung bình, vì các số trung bình cộng được với nhau (Chương 4). Trong truyện, ta đã chứng minh con bướm trở lại trên con phố. Với mạng lưới phố, ta lấy một ước lượng của cuốn giáo trình, còn với không gian thì ta lấy cả kết quả. Năm nơi của con cọp đều hồi quy dương. Với con bướm trên con phố, ngọn đèn ở nhà là hồi quy không. Trên mạng lưới phố cũng vậy, nhưng điều này ta chưa chứng minh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hồi quy | Con bướm trên con phố | Biết chắc sẽ trở lại |
| Không hồi quy | Con bướm bay được cả lên và xuống | Nhận ra cuộc đi có thể lạc mất |
| Cho con phố một điểm cuối | Ô cửa sổ mở ở ngọn đèn số 4 | Từ ngọn đèn số 1, xác suất là $\frac1N$ |
| Đếm số lần ghé | $r=\frac f{1-f}$ | Kết luận mà không phải theo dõi cuộc đi nào |
| Thời gian trung bình vô hạn | Tám giờ có súp mà con bướm chưa về | Trở lại chắc chắn vẫn có thể không có thời gian trung bình hữu hạn |

## Thử nghĩ xem

1. Ô cửa sổ ở ngọn đèn số 3, con bướm ở ngọn đèn số 1. Xác suất để nó tới cửa sổ trước khi về nhà là bao nhiêu? Trung bình nó bay bao nhiêu lần thì tới một trong hai chỗ ấy?
2. Những ô nào trên bàn cờ thứ nhất của Oliver là hồi quy, những ô nào không hồi quy? Các ô là cổng, cầu thang, ao, thuyền và bánh.
3. Một con mèo trở lại một chiếc ghế với xác suất $\frac34$, và sau mỗi lần trở lại mọi thứ bắt đầu lại từ đầu. Trung bình nó trở lại bao nhiêu lần?

::: {.answers}
**Lời giải.** 1. Xác suất là $\frac13$, vì ba bước bằng nhau đi từ $0$ đến $1$. Số lần bay trung bình là $1\cdot(3-1)=2$. Thử lại: từ ngọn đèn số 1 và từ ngọn đèn số 2 đều là $2$, và $2=1+\frac12\cdot0+\frac12\cdot2$. 2. Ao và thuyền làm thành một lớp đóng hữu hạn, còn cái bánh một mình là một lớp đóng, nên ba ô này hồi quy. Cổng và cầu thang không hồi quy: từ cổng, đồng xu có thể đưa xuống ao, và từ đó không ai quay lại cổng hay cầu thang nữa. 3. Từ $r=\frac34(1+r)$ ta được $\frac14r=\frac34$, vậy $r=3$.
:::

## Ghi chú lịch sử

**Một câu hỏi về mạng lưới phố.** George Pólya sinh ở Budapest và đang dạy ở Zürich khi ông công bố định lý này vào năm 1921. Nhan đề bài báo trên tạp chí Mathematische Annalen có nói đến những con phố: "Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz", nghĩa là một bài toán xác suất về việc đi lang thang trong mạng lưới phố. Ông chứng minh rằng người đi sẽ trở lại điểm xuất phát với xác suất $1$ khi có một chiều hoặc hai chiều, còn từ ba chiều trở lên thì không.

*Nguồn: MacTutor, "George Pólya". G. Pólya, Mathematische Annalen 84 (1921), 149-160.*

**Con số 0,3405.** Biết rằng con bướm trong không gian có thể đi mất là một chuyện. Biết nó trở lại với xác suất bao nhiêu là chuyện khác. Năm 1939 George Watson tính được tích phân đứng sau con số này. Xác suất trở lại khoảng $0{,}340537$. Với cuộc đi trong không gian bốn chiều, nó nhỏ hơn, khoảng $0{,}1932$.

*Nguồn: E. W. Weisstein, "Pólya's Random Walk Constants", MathWorld.*

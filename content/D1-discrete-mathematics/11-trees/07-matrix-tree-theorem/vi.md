---
title: Cỗ máy đếm cây
form: 2
quote: "Tôi chỉ hỏi một con số, thế mà họ đẩy đến cho tôi bốn mươi chín con số có bánh xe."
by: "Ông trưởng đảo Eld, lúc cỗ máy được đưa vào phòng họp"
---

Nói thì chẳng mất đồng nào, nên các ông trưởng đảo đã nói: mỗi tấm lưới mắc được dưới mười một chiếc cầu sẽ được sáng đèn một buổi tối, để không chiếc cầu nào phải tủi thân. Người phải mắc cáp là bà Dallisk, và bà chỉ hỏi cần gói theo cơm tối cho bao nhiêu buổi.

Oliver đi đếm. Cậu vẽ mỗi tấm lưới lên một tấm thẻ, xếp thẻ thành chồng, và được 139. Cho chắc, cậu làm lại với thẻ mới, lần này được 151. Chồng thứ ba có 144. Một tấm lưới bị bỏ sót không để lại chỗ hở nào trong chồng thẻ, còn một tấm bị vẽ hai lần thì trông vẫn hiền lành như mọi tấm khác. Thế là cậu có ba con số mà không biết có con số nào đúng hay không.

Các bức điện ở truyện 11.6 không giúp được cậu. Chúng đếm số lưới khi giữa hai đảo nào cũng mắc cáp được, còn ở đây cáp chỉ treo được dưới cầu. Các chiếc cầu nối Arn với Bor, Arn với Dun, Bor với Cal, Bor với Dun, Bor với Eld, Cal với Eld, Cal với Fyr, Cal với Gor, Dun với Eld, Eld với Fyr và Fyr với Gor.

![Hình 1. Bảy hòn đảo và mười một chiếc cầu. Cạnh mỗi đảo có ghi số cầu của đảo ấy.](figs/01-vi.svg)

Thấy vậy, giáo sư Abel cho xe đẩy chở cỗ máy của ông sang. Đó là một khung gỗ có bảy hàng, mỗi hàng bảy bánh xe, mỗi bánh xe hiện một con số. Bên hông máy có một tay quay. "Nó không thích xem thẻ," ông nói. "Phải viết bản đồ thành bảng thì nó mới chịu."

## Bản đồ biến thành bảng

Trước hết ta thử ở chỗ đã biết đáp số. Chỉ lấy Arn, Bor, Dun và Eld cùng năm chiếc cầu giữa chúng. Một tấm lưới cần ba sợi cáp. Ở truyện 11.3, ta có mười cách chọn ba trong năm chiếc cầu, và hai cách trong số đó khép thành vòng. Thế là có $8$ tấm lưới, và cỗ máy phải nói ra số tám.

Mỗi đảo có một hàng và một cột. Ở chỗ hàng và cột của cùng một đảo gặp nhau, ta ghi đảo ấy có bao nhiêu cầu. Những chỗ này làm thành **đường chéo chính**, đi từ góc trên bên trái xuống góc dưới bên phải. Ở mọi chỗ khác, ta ghi $-1$ nếu giữa hai đảo có cầu, và ghi $0$ nếu không có.

| | Arn | Bor | Dun | Eld |
|---|---:|---:|---:|---:|
| **Arn** | 2 | -1 | -1 | 0 |
| **Bor** | -1 | 3 | -1 | -1 |
| **Dun** | -1 | -1 | 3 | -1 |
| **Eld** | 0 | -1 | -1 | 2 |

Một bảng số như thế gọi là ma trận, và bảng này là **ma trận Laplace** của đồ thị. Mỗi hàng cộng lại bằng 0, vì mỗi chiếc cầu của một đảo được tính một lần trong số cầu của đảo và một lần dưới dạng $-1$.

**Định thức** là một con số tính ra từ mọi số của một bảng vuông. Với bảng hai hàng $\begin{pmatrix}a&b\\c&d\end{pmatrix}$, định thức là $ad-bc$, còn bảng lớn hơn thì dùng ba quy tắc mà thu nhỏ dần cho đến khi còn hai hàng. Các quy tắc này được chứng minh ở chương 7 của tập A1. *Cộng vào một hàng một bội của hàng khác thì định thức không đổi. Nếu trong cột đầu tiên, mọi số bên dưới số thứ nhất đều là 0, thì định thức bằng số thứ nhất ấy nhân với định thức của phần còn lại sau khi bỏ hàng đầu và cột đầu. Nếu có một hàng toàn số 0 thì định thức bằng 0.*

Oliver chỉnh đủ mười sáu bánh xe, Alice quay tay quay, và máy hiện số 0.

Không ra 0 mới là lạ. Bảng này đọc ngang hay đọc dọc đều như nhau, nên mỗi cột cộng lại cũng bằng 0. Cộng mọi hàng khác vào hàng cuối thì hàng cuối toàn số 0. Bản đồ nào cũng thế cả, nên để nguyên cả bảng thì không đếm được lưới.

## Bớt đi một đảo

Nhưng hàng cuối vốn đã thừa, vì suy được từ các hàng kia. Ta gạch bỏ một đảo, chẳng hạn Eld, cả hàng *lẫn* cột của nó. Thế thì mọi điều về Eld mất hết sao? Không. Hàng của Bor vẫn ghi số 3, mà trong hàng chỉ còn thấy hai chiếc cầu. Chiếc thứ ba hẳn phải đi đến hòn đảo vắng mặt.

![Hình 2. Bên trái là bốn hòn đảo. Bên phải là bảng của chúng, với hàng và cột của Eld đã bị gạch.](figs/02-vi.svg)

Lần này Alice quay chậm để ai cầm bút chì cũng theo kịp. Một nửa hàng thứ nhất được cộng vào hàng thứ hai và vào hàng thứ ba.

$$\begin{pmatrix}2&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}\ \to\ \begin{pmatrix}2&-1&-1\\0&\frac52&-\frac32\\0&-\frac32&\frac52\end{pmatrix}$$

Dưới số 2 chỉ còn toàn số 0, nên định thức là

$$2\cdot\left(\frac52\cdot\frac52-\frac32\cdot\frac32\right)=2\cdot\left(\frac{25}4-\frac94\right)=2\cdot 4=8.$$

Tám! Gạch Arn, Bor hay Dun thay cho Eld thì cũng vẫn ra tám. Hai bạn bắt đầu tò mò và đưa cho máy thêm vài bản đồ nhỏ. Với ba đảo làm thành vòng thì tính nhẩm cũng được: bỏ đảo thứ ba, bảng là $\begin{pmatrix}2&-1\\-1&2\end{pmatrix}$, và $2\cdot2-1=3$.

![Hình 3. Năm bản đồ nhỏ. Dưới mỗi bản đồ là bảng của nó sau khi bỏ hòn đảo màu xám, và dưới bảng là định thức.](figs/03-vi.svg)

| Bản đồ | Định thức | Số lưới |
|---|---:|---|
| Vòng ba đảo | 3 | thiếu một trong ba sợi cáp |
| Vòng bốn đảo | 4 | thiếu một trong bốn sợi cáp |
| Năm chiếc cầu | 8 | mười cách chọn, bớt hai vòng |
| Đủ sáu chiếc cầu | 16 | như ở truyện 11.6 |
| Hai cặp rời nhau | 0 | không có, bản đồ gồm hai mảng |

::: {.verse}
**Cách chỉnh bánh xe**

| Số cầu đường chéo ghi vào,
| Có cầu: trừ một, chỗ nào trống: không.
| Gạch đi một đảo, quay vòng,
| Số ra là số lưới trong bản đồ.
:::

Năm lần đều khớp. Nhưng một cỗ máy chỉ biết cộng hàng này vào hàng kia thì hiểu gì về dây cáp?

## Bỏ một chiếc cầu, kéo sát một chiếc cầu

Lấy một chiếc cầu ở hòn đảo đã gạch, chẳng hạn cầu từ Bor đến Eld, rồi hỏi từng tấm trong tám tấm lưới xem có mắc cáp ở đó không.

*Những tấm không mắc.* Ta bỏ chiếc cầu ấy đi. Khi đó Arn, Bor và Dun làm thành một vòng, còn Eld chỉ bám vào Dun. Vòng phải hở ở một trong ba chỗ, nên có $3$ tấm lưới.

*Những tấm có mắc.* Trong những tấm này, Bor và Eld luôn nối với nhau. Ta cứ kéo sợi cáp ấy cho đến khi hai đảo chạm nhau và nhập làm một. Bây giờ có ba hòn đảo và bốn chiếc cầu, trong đó hai chiếc nằm cạnh nhau, cùng đi từ Dun đến đảo mới.

![Hình 4. Cầu từ B đến E được kéo sát. Cầu từ D đến B và cầu từ D đến E thành ra nằm cạnh nhau.](figs/04-vi.svg)

Ở truyện 11.1, các ông trưởng đảo không cho mắc hai sợi cáp giữa cùng hai đảo. Còn ở đây, hai chiếc cầu nằm cạnh nhau là do kéo mà ra, và phải giữ cả hai, vì trước đó chúng là hai chiếc khác nhau. Một tấm lưới bây giờ cần hai sợi cáp. Có sáu cách chọn hai trong bốn chiếc cầu, và chỉ khi chọn đúng hai chiếc nằm cạnh nhau thì mới thành vòng. Thế là có $5$ tấm lưới. Thêm lại sợi cáp đã kéo sát, mỗi tấm này là một tấm lưới mà ta đang tìm.

![Hình 5. Tám tấm lưới được chia làm hai phần. Ở giữa, cầu từ Bor đến Eld bị bỏ đi, bên phải nó được kéo sát. Dưới mỗi bản đồ là bảng của nó sau khi bỏ Eld.](figs/05-vi.svg)

Ta được $8=3+5$. Bây giờ hãy xem trong bảng có gì thay đổi. Eld đã bị gạch. Nếu bỏ cầu thì chỉ một con số thay đổi: số 3 của Bor thành số 2. Nếu kéo sát thì Bor nằm luôn trên hòn đảo đã gạch, nên hàng và cột của Bor cũng bị gạch theo. Định thức có một quy tắc hợp với chuyện này. Với bảng hai hàng thì thấy ngay. Cho số đầu tiên giảm đi 1:

$$\det\begin{pmatrix}a-1&b\\c&d\end{pmatrix}=(a-1)d-bc=(ad-bc)-d.$$

Định thức giảm đi đúng $d$, mà $d$ là phần còn lại khi gạch hàng và cột của số vừa đổi. Với bảng lớn hơn cũng thế (chương 7 của tập A1): *khi một số trên đường chéo chính giảm đi 1, định thức giảm đi một lượng bằng định thức của bảng đã bỏ hàng và cột của số ấy.* Với bảng của ta, quy tắc cho

$$\det\begin{pmatrix}2&-1&-1\\-1&3&-1\\-1&-1&3\end{pmatrix}=\det\begin{pmatrix}2&-1&-1\\-1&2&-1\\-1&-1&3\end{pmatrix}+\det\begin{pmatrix}2&-1\\-1&3\end{pmatrix},$$

và lại đúng là $8=3+5$. Số lưới và định thức được chia ra theo cùng một cách.

Với mỗi bản đồ nhỏ hơn, ta lại chia như thế, rồi chia nữa. (Nếu giữa hai đảo có $k$ chiếc cầu cạnh nhau thì trong bảng ghi $-k$. Nếu kéo sát một trong hai chiếc cầu như thế thì chiếc kia thành ra đi từ đảo mới về chính nó. Không tấm lưới nào dùng được nó, nên ta bỏ nó đi.) Mỗi lần chia, bản đồ bớt đi một chiếc cầu hoặc một hòn đảo, nên sẽ có lúc phải dừng. Lúc dừng thì ra sao?

- Chỉ còn hai đảo, với $k$ chiếc cầu ở giữa. Khi ấy có $k$ tấm lưới, và bảng sau khi bỏ một đảo chỉ là con số $k$.
- Còn nhiều đảo hơn, nhưng đảo đã gạch không còn chiếc cầu nào. Khi ấy không có tấm lưới nào. Trong bảng, không hàng nào có cầu đến hòn đảo vắng mặt, nên hàng nào cộng lại cũng bằng 0, và định thức bằng 0.

Lúc dừng thì hai con số bằng nhau, còn dọc đường chúng được chia ra và cộng lại theo cùng một cách. Thế nên chúng bằng nhau với mọi bản đồ, dù gạch đảo nào. Đó là **định lý ma trận cây**, còn gọi là định lý Kirchhoff.

::: {.verse}
**Tám là ba cộng năm**

| Hỏi từng lưới: có cầu này?
| Bên không, bên có, chia ngay hai phần.
| Bỏ cầu, đếm lấy một lần,
| Kéo liền, đếm nữa, cộng dần là ra.
:::

## Bốn mươi chín bánh xe

Đến lượt bản đồ lớn. Lại gạch Eld. Sáu đảo kia xếp theo thứ tự nào cũng được: hai đảo đổi chỗ cho nhau thì có hai hàng và hai cột đổi chỗ, nên định thức đổi dấu hai lần. Alice xếp Arn, Gor, Dun, Fyr, Bor, Cal, vì như thế có nhiều số 0 ở phía trước. Chỉ cần quay bốn lượt, mỗi lượt cho một hàng được cộng vào các hàng khác:

| Lấy hàng này | nhân với | cộng vào hàng của |
|---|---:|---|
| Arn | $\frac12$ | Dun và Bor |
| Gor | $\frac12$ | Fyr và Cal |
| Dun | $\frac35$ | Bor |
| Fyr | $\frac35$ | Cal |

![Hình 6. Bảng sau khi bỏ Eld, trước và sau bốn lượt quay.](figs/06-vi.svg)

Trong bốn cột đầu, bên dưới đường chéo chính bây giờ toàn số 0. Ta lấy bốn số trên đường chéo ấy, rồi đến bảng nhỏ của Bor và Cal:

$$\begin{gathered}2\cdot2\cdot\frac52\cdot\frac52=25,\qquad \frac{13}5\cdot\frac{13}5-1=\frac{169}{25}-\frac{25}{25}=\frac{144}{25},\\25\cdot\frac{144}{25}=144.\end{gathered}$$

Có $144$ tấm lưới. Chồng thẻ thứ ba có đúng số ấy, nhưng biết đâu trong chồng vẫn thiếu một tấm mà lại có tấm khác hai lần. Nhân đây ta giữ được một lời hứa ở truyện 11.3. Có $462$ cách chọn sáu trong mười một chiếc cầu. Trong đó $144$ cách cho một tấm lưới, còn $462-144=318$ cách kia thế nào cũng để một nơi nào đó tối đèn.

Thế còn chồng thẻ? Với mấy hòn đảo của ta, nó chỉ hơi phiền. Nhưng với một nghìn hòn đảo, giữa hai đảo nào cũng có cầu, thì theo công thức Cayley có $1000^{998}$ tấm lưới, và không ai vẽ nổi. Bảng thì chỉ có một nghìn hàng. Muốn dọn sạch nó cần khoảng $1000^3$ phép tính nhỏ, và máy tính làm được việc đó.

## Con đường đã đi

![Hình 7. Con đường của câu chuyện này.](figs/07-vi.svg)

Bà Dallisk ghi *144 buổi tối* vào sổ, rồi không ngẩng lên, ghi thêm tiền công của một buổi. Các ông trưởng đảo đọc xong thì thấy rằng tấm lưới rẻ nhất xưa nay vẫn công bằng với mọi người, và cứ để nó ở nguyên chỗ cũ là hơn.

Cỗ máy lại lên xe đẩy ra về. Trong phòng thí nghiệm chỉ có hạt đậu, que tăm và một tấm bản đồ chưa ai nhìn thấy. Nếu không ai nói trước đáp số, bạn sẽ gặp lại ở đó được bao nhiêu điều đã học?

## Bí mật toán học

> Cho $G$ là một đồ thị với các đỉnh $1,\dots,n$, trong đó $n\ge 2$. **Ma trận Laplace** của $G$ là $L=D-A$. Ở đây $D$ có bậc của các đỉnh trên đường chéo chính và số 0 ở mọi chỗ khác, còn $A$ là ma trận kề, ghi 1 nếu hai đỉnh kề nhau và ghi 0 nếu không. Như vậy
> $$L_{vv}=\deg v,\qquad L_{uv}=-1\ \text{nếu } uv \text{ là cạnh},\qquad L_{uv}=0\ \text{nếu không}.$$
> Mỗi hàng của $L$ cộng lại bằng 0, nên $\det L=0$.
>
> **Định lý ma trận cây (định lý Kirchhoff).** Gọi $L_v$ là ma trận còn lại sau khi gạch hàng và cột của $v$ khỏi $L$. Khi đó với mọi đỉnh $v$
> $$\tau(G)=\det L_v,$$
> trong đó $\tau(G)$ là số cây khung của $G$.
>
> Đặc biệt, $\det L_v=0$ khi và chỉ khi $G$ không liên thông.
>
> **Lý do.** Với mỗi cạnh $e$ ta có $\tau(G)=\tau(G-e)+\tau(G/e)$. Ở đây $G-e$ là đồ thị đã bỏ cạnh $e$, còn trong $G/e$ hai đầu của $e$ đã nhập thành một đỉnh. Định thức cũng được chia theo cách ấy. Hai việc này gọi là *xóa cạnh* và *co cạnh*.

Đọc $\tau(G)$ là "tau của $G$". Trong $G/e$ có thể có nhiều cạnh giữa cùng hai đỉnh. Nếu có $k$ cạnh như thế thì ma trận ghi $-k$ ở chỗ ấy. Chữ "cây" trong tên định lý chỉ các cây khung, tức là những tấm lưới trong truyện.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ma trận Laplace | Bảy hàng bánh xe | Biến bản đồ thành các con số |
| Để nguyên cả bảng | Máy hiện số 0 | Thừa một đảo |
| Gạch bỏ một đảo | Hàng của Bor vẫn nhớ ba chiếc cầu | Định thức còn lại đếm số lưới |
| Bỏ cầu hoặc kéo sát | Tám là ba cộng năm | Lý do của định lý |
| Dọn các hàng | Bốn lượt quay | Đếm mà không cần vẽ |
| Số 0 | Hai cặp đảo rời nhau | Cho biết bản đồ gồm nhiều mảng |

## Thử nghĩ xem

1. Arn, Bor và Dun nằm thành dãy, có một chiếc cầu từ Arn đến Bor và một chiếc từ Bor đến Dun. Gạch Bor thì ra số mấy, gạch Arn thì ra số mấy? Vì sao phải như vậy?
2. Sao không dùng một bảng đơn giản hơn, chỗ nào có cầu thì ghi 1, còn lại ghi 0? Hãy thử với dãy đảo ở câu 1.
3. Với một bản đồ mới, máy hiện số 1. Bản đồ ấy trông ra sao?

::: {.answers}
**Lời giải.**

1. Bỏ Bor thì bảng là $\begin{pmatrix}1&0\\0&1\end{pmatrix}$, và $1\cdot1-0=1$. Bỏ Arn thì bảng là $\begin{pmatrix}2&-1\\-1&1\end{pmatrix}$, và $2\cdot1-1=1$. Bản đồ ấy vốn đã là cây, nên chỉ có một tấm lưới, là chính nó.
2. Nếu gạch Bor thì trong bảng chỉ còn toàn số 0, vì giữa Arn và Dun không có cầu. Định thức bằng 0, trong khi vẫn có một tấm lưới. Các số trên đường chéo chính là cần thiết: chúng giữ lại những chiếc cầu đi đến hòn đảo đã gạch.
3. Có đúng một tấm lưới, nên bản đồ liền một mảng. Nó không có vòng, vì một vòng có thể mở ở nhiều chỗ, và mỗi chỗ cho một tấm lưới khác. Bản đồ ấy chính là một cây.
:::

## Ghi chú lịch sử

**Chàng sinh viên và các mạng dây điện.** Gustav Kirchhoff sinh ra và học đại học ở Königsberg. Năm 1845, ông tìm ra các định luật về dòng điện trong một mạng dây gặp nhau ở các nút. Nhờ chúng, ta tính được các dòng điện từ một hệ phương trình. Hai năm sau, năm 1847, ông công bố một bài báo về cách giải các phương trình ấy, và trong đó có công thức đếm số cây khung. Ngày nay định lý này cũng được gọi theo tên ông.

*Nguồn: MacTutor History of Mathematics, "Gustav Robert Kirchhoff", mathshistory.st-andrews.ac.uk/Biographies/Kirchhoff; Eric W. Weisstein, "Matrix Tree Theorem", mathworld.wolfram.com/MatrixTreeTheorem.html; M. J. Kozdron, L. M. Richards, D. W. Stroock, arxiv.org/abs/1306.2059, truy cập ngày 31 tháng 12 năm 2026.*

**Chọn cây bằng may rủi.** Năm 1847, khi Kirchhoff viết bài báo ấy, đại số ma trận chỉ mới chớm bắt đầu. Năm 1996, David Wilson đến với các cây khung từ một phía khác. Ông đưa ra một cách chọn ngẫu nhiên một cây khung của đồ thị, sao cho cây nào cũng có cơ hội như nhau, mà không cần biết có tất cả bao nhiêu cây. Michael Kozdron, Larissa Richards và Daniel Stroock đã chỉ ra rằng từ cách làm ấy có thể đi ngược về công thức của Kirchhoff. Nếu mọi cây có cơ hội như nhau thì số cây bằng 1 chia cho xác suất chọn trúng một cây cho trước.

*Nguồn: M. J. Kozdron, L. M. Richards, D. W. Stroock, "Determinants, their applications to Markov processes, and a random walk proof of Kirchhoff's matrix tree theorem", arxiv.org/abs/1306.2059, truy cập ngày 31 tháng 12 năm 2026.*

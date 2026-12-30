---
title: Hai lần biến đổi một mảnh đất
form: 2
---

Bê một tấm cỏ thì phải để mặt xanh lên trên. Oliver học được điều ấy ở cầu thang, nên lúc bước vào sảnh của những cánh cổng, cậu có một tấm cỏ vuông mỗi chiều một mét trên khay và khá nhiều đất trên tóc. Bác đo đất muốn có một bãi cỏ sau nhà. Bác chỉ mua một tấm, vì một tấm thì rẻ, phần còn lại để hai cánh cổng ở cuối sảnh lo.

Trên cổng thứ nhất đề số $6$, trên cổng thứ hai đề số $2$. Ai cũng biết số ấy nghĩa là gì: đất đi qua thì rộng ra bấy nhiêu lần. Dọc đường Oliver đã cộng hai số lại. Cậu bảo bác đo đất cứ dọn sẵn một khoảnh đủ cho tám tấm cỏ, và nhìn qua cửa sổ có thể thấy bác đang cuốc. Hai cánh cổng đứng nối nhau thì ứng với con số nào?

![Hình 1. Một tấm cỏ vuông, hai cánh cổng và khoảnh đất đang được dọn.](figs/01-vi.svg)

## Mười hai ô cỏ trên khoảnh đất tám ô

Cổng thứ nhất, $A$, làm mọi vật rộng gấp đôi và dài gấp ba. Cổng thứ hai, $B$, vừa kéo giãn theo một phương vừa xô lệch sang bên.

$$A=\begin{pmatrix}2&0\\0&3\end{pmatrix},\qquad B=\begin{pmatrix}1&1\\0&2\end{pmatrix}$$

Mỗi cột cho biết một cạnh của ô vuông đơn vị đi đến đâu. Vậy ra khỏi cổng thứ nhất, tấm cỏ thành hình chữ nhật $2$ mét nhân $3$ mét, diện tích là $6$. Rồi tấm cỏ đi tiếp vào cổng thứ hai.

Cổng chẳng bao giờ hỏi khách vừa ở đâu tới. Cổng $B$ thấy sáu ô cỏ nằm sát nhau, và làm với từng ô điều vẫn làm với mọi ô vuông: biến ô ấy thành một miếng nghiêng có diện tích $2$. Sáu miếng, mỗi miếng $2$ mét vuông, là $12$ mét vuông chứ không phải $8$.

![Hình 2. Cổng thứ nhất cho ra sáu ô cỏ. Cổng thứ hai biến mỗi ô thành một miếng có diện tích 2.](figs/02-vi.svg)

| Tấm cỏ | Hai cạnh | Diện tích |
|---|---|---:|
| Trên khay | $(1,0)$ và $(0,1)$ | 1 |
| Sau cổng $A$ | $(2,0)$ và $(0,3)$ | 6 |
| Sau cả cổng $B$ | $(2,0)$ và $(3,6)$ | 12 |

Bác đo đất trải cỏ lên khoảnh đất vừa dọn. Cỏ phủ kín khoảnh đất. Rồi cỏ phủ luôn lối đi trong vườn, cái cuốc, và cái ghế dài có con mèo đang ngủ.

::: {.verse}
**Bãi cỏ**

| "Sáu thêm hai là tám,
| Tám ô đủ rồi mà!"
| Cỏ qua hai cánh cổng
| Cứ thế mà trải ra.
|
| Kín đất rồi kín lối,
| Kín cuốc, kín ghế dài.
| Có cục gì động đậy:
| Con mèo chui ra ngoài.
|
| Alice ngồi đếm lại:
| "Sáu ô, mỗi thành đôi,
| Mười hai ô tất cả,
| Bác dọn thiếu bốn rồi!"
:::

Hai cánh cổng nối nhau làm thành một cánh cổng mới, có ma trận là tích của hai ma trận, như ở truyện 3.2. Ta viết $BA$, cổng đi trước đứng bên phải, vì cổng ấy đứng cạnh mũi tên sắp bước vào: $BA\mathbf v$ nghĩa là $A$ nhận mũi tên $\mathbf v$ trước, rồi $B$ nhận kết quả.

$$BA=\begin{pmatrix}2&3\\0&6\end{pmatrix},\qquad \det(BA)=2\times6-3\times0=12$$

Định thức của tích bằng tích các định thức. Đó là **quy tắc nhân định thức**:

$$\det(BA)=\det B\,\det A$$

## Khi không còn ô vuông nào để đếm

Vừa rồi đếm được dễ dàng vì cổng thứ nhất để lại những ô vuông nguyên vẹn. Phần lớn các cổng để lại một mảnh nghiêng, và trong đó không có ô vuông trọn vẹn nào nữa. Cô bé Alice muốn một lý do không cần đến việc đếm ô.

Hãy lấy hai cạnh $\mathbf a_1$ và $\mathbf a_2$ tùy ý, cho đi qua $B$, rồi đo mảnh đất ở phía bên kia. Mỗi cặp cạnh như thế cho một con số. Ta thử con số ấy bằng các điều luật ở truyện 7.2. Nếu một cạnh dài gấp ba thì ảnh của cạnh ấy sau cổng cũng dài gấp ba, nên diện tích gấp ba. Nếu một cạnh gồm hai mũi tên nối đuôi nhau thì ảnh của cạnh ấy cũng gồm hai mũi tên nối đuôi nhau, và hai diện tích cộng lại. Nếu hai cạnh trùng nhau thì hai ảnh cũng trùng nhau, và diện tích bằng $0$.

Vậy sau cổng các điều luật vẫn đúng y như trước cổng. Chỉ khác một chỗ: ô vuông đơn vị cho $\det B$ chứ không cho $1$. Ở truyện 7.2, các điều luật dẫn ta từng bước đến con số của một mảnh đất, và mãi bước cuối cùng mới dùng đến ô vuông đơn vị. Mọi bước ấy đều lặp lại được ở đây. Chỉ đến cuối, chỗ nào trước kia viết $1$ thì nay viết $\det B$, nên cả kết quả được nhân với $\det B$.

$$\det(B\mathbf a_1,B\mathbf a_2)=\det B\,\det(\mathbf a_1,\mathbf a_2)$$

Khi $\mathbf a_1$ và $\mathbf a_2$ là hai cột của $A$ thì đây chính là quy tắc nhân. Suốt từ đầu ta không hề dựa vào việc chỉ có hai cạnh, nên quy tắc cũng đúng cho những cái hộp có ba cạnh và cho ma trận vuông mọi cỡ.

Truyện 7.3 thật ra đã dùng quy tắc này mà không nói. Mỗi bước biến đổi hàng là một cánh cổng nhỏ: đẩy có số $1$, đổi chỗ có số $-1$, nhân đôi một hàng có số $2$. Ta đã nhân tất cả những số ấy với nhau.

## Vẫn hai cánh cổng, đổi thứ tự

Bác đo đất thích một bãi cỏ bớt nghiêng hơn. Thế là cỏ được cuộn lại, cho qua $B$ trước rồi mới qua $A$.

$$AB=\begin{pmatrix}2&2\\0&6\end{pmatrix},\qquad \det(AB)=2\times6-2\times0=12$$

Bãi cỏ này có hai cạnh $(2,0)$ và $(2,6)$. Hình dạng thì khác, và $AB$ là một cánh cổng khác hẳn $BA$. Nhưng diện tích vẫn là $12$. Không thể khác được, vì $6\times2$ và $2\times6$ là cùng một số. Đổi thứ tự thì có thể mất hình dạng cũ, còn diện tích thì không.

![Hình 3. Hai bãi cỏ đều rộng mười hai mét vuông. Chỉ có thứ tự hai cánh cổng là khác.](figs/03-vi.svg)

## Đường về

Nếu muốn lấy lại tấm cỏ vuông ban đầu thì sao? Đường quay về qua cổng $A$ gọi là $A^{-1}$, ma trận nghịch đảo của truyện 3.3. Đường về thu chiều rộng còn một nửa và chiều dài còn một phần ba. Đi ra rồi trở về thì cũng như đứng yên, mà đứng yên có số $1$. Vậy theo quy tắc nhân,

$$\det(A^{-1})\,\det A=1,\qquad \det(A^{-1})=\frac{1}{\det A}=\frac16$$

![Hình 4. Đi ra qua cổng số 6, trở về qua cổng số 1/6.](figs/04-vi.svg)

Nếu cánh cổng có số $0$ thì đường về phải có một con số nhân với $0$ mà ra $1$. Không có số nào như thế, nên không có đường về. Tấm cỏ đã bị ép thành một vạch, và nhìn cái vạch thì chẳng ai biết được tấm cỏ từng rộng bao nhiêu.

Nếu con số khác $0$ thì lúc nào cũng có đường về. Khi ấy phép khử tìm được ở mỗi cột một số để làm việc, như trong truyện 7.3, và cứ thế đi tiếp cho đến khi chỉ còn ma trận đơn vị. Bước khử nào cũng làm ngược lại được, nên cả cánh cổng cũng đi ngược lại được. Ta chỉ cần hỏi một con số: ma trận nghịch đảo tồn tại khi và chỉ khi $\det A\ne0$.

Đường về còn giải được một nỗi băn khoăn cũ của bác đo đất. Bác vẽ bản đồ theo hướng bắc, còn ông hàng xóm vẽ theo dòng sông. Với cùng một cánh cổng, hai người có tìm ra con số như nhau không? Gọi $S$ là phép chuyển từ bản đồ của ông hàng xóm sang bản đồ của bác. Ông hàng xóm có thể chuyển sang bản đồ kia, đi qua cổng, rồi trở lại bản đồ của mình. Ba con số lần lượt là $\det S$, $6$ và $1/\det S$, nhân lại được $6$. Con số ấy là của cánh cổng, không phải của bản đồ.

## Một tấm gương, rồi thêm một tấm gương

Dấu cũng được nhân với nhau. Cánh cổng lật úp tấm cỏ, giống như hình trong gương, có số $-1$. Rễ ngửa lên trời, nhưng diện tích vẫn thế. Thêm một tấm gương nữa thì được $(-1)\times(-1)=1$, và mặt xanh lại hướng lên trên.

![Hình 5. Qua một tấm gương, ta thấy rễ. Qua hai tấm gương, tấm cỏ chỉ bị xoay đi.](figs/05-vi.svg)

Tấm cỏ không nhất thiết phải nằm y như cũ. Trong hình, tấm gương thứ nhất (nét đứt) đứng thẳng và đổi trái thành phải. Tấm thứ hai đặt chéo và đổi phương ngang thành phương dọc. Cả hai gộp lại là một phần tư vòng quay. Trong mặt phẳng, mọi cánh cổng giữ nguyên các độ dài đều thuộc hai loại này. Chúng biến một hình vuông cạnh $1$ thành một hình vuông cạnh $1$, nên con số của chúng chỉ có thể là $1$ hoặc $-1$: phép quay có số $1$, phép soi gương có số $-1$.

| Cánh cổng | Con số | Đi qua hai lần |
|---|---:|---:|
| Đẩy | 1 | 1 |
| Quay một phần tư vòng | 1 | 1 |
| Soi gương | −1 | 1 |
| Rộng gấp đôi | 2 | 4 |
| Rộng còn một nửa | 1/2 | 1/4 |
| Ép tất cả vào một đường thẳng | 0 | 0 |

## Mười lần qua cùng một cánh cổng

Trong sảnh còn cánh cổng thứ ba, trông khiêm tốn, đề số $2$. Cổng này kéo một cạnh của tấm cỏ dài gấp đôi rồi quay tấm cỏ một phần tư vòng, để lần sau đến lượt cạnh kia được nhân đôi. Oliver tự hỏi đi qua đó mười lần thì sao. Cậu đã cẩn thận hơn trước, nhưng việc này xem ra chắc chắn: mười lần gấp đôi là hai mươi.

Sau lần thứ năm, tấm cỏ rộng $32$ mét vuông, và Oliver thôi không bê nữa. Sau lần thứ tám, tấm cỏ rộng $256$ mét vuông, và giáo sư trèo lên bàn. Sau lần thứ mười, cỏ nằm kín từ tường này sang tường kia. Sảnh dài $32$ mét và rộng $32$ mét.

![Hình 6. Mỗi lần qua cổng, tấm cỏ rộng gấp đôi. Sau mười lần, cỏ phủ kín sảnh.](figs/06-vi.svg)

$$\det(A^{10})=(\det A)^{10},\qquad 2^{10}=1024$$

Bác đo đất cho cỏ đi ngược lại qua cổng nghịch đảo, mỗi lần diện tích chỉ còn một nửa, nhưng trong lúc bối rối bác đếm đến hai mươi thay vì mười. Thế là thừa mười lần, và cỏ chỉ còn $1/1024$ mét vuông. Đó là một ô vuông mỗi cạnh chừng ba xăng-ti-mét, ở giữa có một bông cúc dại.

## Cánh cửa quá hẹp

Bên hông sảnh có một cánh cửa dẹt như khe hòm thư. Một khối đất cỏ dày chui vào đó thì khi ra chỉ còn là một hình vẽ trên giấy. Ma trận $C$ của cánh cửa này nhận ba số đo và để lại hai. Cạnh đó là cánh cửa $D$, đưa hình vẽ trở lại không gian, với bề dày $0$.

$$C=\begin{pmatrix}1&0&0\\0&1&0\end{pmatrix},\qquad D=\begin{pmatrix}1&0\\0&1\\0&0\end{pmatrix}$$

Trên một cánh cửa như thế nên đề số mấy? Không số nào cả. Đi vào là thể tích, đi ra là diện tích, và chẳng ai nói được diện tích gấp mấy lần thể tích. Quy tắc nhân im lặng ở đây, và thứ tự hai cánh cửa bỗng trở nên quan trọng. Qua $D$ trước rồi qua $C$ thì hình vẽ nào cũng trở lại như cũ, và $\det(CD)=1$. Qua $C$ trước rồi qua $D$ thì bề dày của khối đất mất hẳn, và $\det(DC)=0$.

![Hình 7. Từ tờ giấy vào không gian rồi trở lại thì không mất gì. Từ không gian xuống tờ giấy rồi trở lại thì mất bề dày.](figs/07-vi.svg)

Với tổng cũng không có quy tắc nào như vậy. Cộng hai ma trận của hai cánh cổng theo từng chỗ, ta được hai hàng $(3,1)$ và $(0,5)$, định thức là $15$. Tổng hai con số là $8$, tích là $12$, chẳng số nào giúp được gì.

## Con đường đã đi

![Hình 8. Một dãy cổng làm gì với một mảnh đất.](figs/08-vi.svg)

Bác đo đất giữ lại bãi cỏ ít nghiêng hơn. Giáo sư viết các quy tắc lên khoảng tường giữa hai cánh cổng, nơi người ta có thì giờ để đọc:

::: {.verse}
**Viết trên tường giữa hai cánh cổng**

| Hai cổng nối tiếp thì nhân,
| Đừng đem cộng lại, dăm lần vẫn sai.
| Cổng nào đi trước mặc ai,
| Dáng hình dẫu khác, đất đai bằng nhau.
| Đi ra gấp sáu, quay đầu,
| Đem chia cho sáu, trước sau vẹn nguyên.
| Số 0 đã ép bẹp liền,
| Chẳng còn lối cũ, chẳng phiền tìm chi.
| Soi gương một lượt, ngược đi,
| Soi thêm lượt nữa tức thì lại xuôi.
| Mười lần gấp đúng gấp đôi,
| Hơn nghìn ô cỏ, hết rồi lối ra.
:::

Bãi cỏ thì phải có viền. Trong kho bác đo đất có đá đỏ và đá xám, nhưng thước dây của bác nằm đâu đó dưới lớp cỏ. Bác chỉ còn một mảnh giấy ghi hai hàng đá như vậy ngày trước dài bao nhiêu, và ở góc giấy ai đó đã viết: phương pháp bí mật, xem phụ lục. Bí mật kiểu gì mà lại đem in vào phụ lục?

## Bí mật toán học

> **Quy tắc nhân.** Với hai ma trận $A$ và $B$ cùng cỡ $n\times n$, $\det(AB)=\det A\,\det B$. Vì vậy cũng có $\det(AB)=\det(BA)$, và $\det(A^k)=(\det A)^k$ với $k=1,2,3,\dots$
>
> **Nghịch đảo.** Ma trận $A$ cỡ $n\times n$ khả nghịch khi và chỉ khi $\det A\ne0$. Khi đó $\det(A^{-1})=1/\det A$, và $\det(S^{-1}AS)=\det A$ với mọi ma trận khả nghịch $S$ cỡ $n\times n$.
>
> **Quay và soi gương.** Nếu $Q^{\mathsf T}Q=I$ thì $\det Q=1$ hoặc $\det Q=-1$.

Tích $AB$ nghĩa là qua $B$ trước rồi qua $A$. Ma trận $S$ chuyển sang bản đồ khác, còn $S^{-1}$ chuyển trở lại. Điều kiện $Q^{\mathsf T}Q=I$ nói rằng các cột của $Q$ dài $1$ và vuông góc với nhau từng đôi một. Đó là những cánh cổng giữ nguyên mọi độ dài. Quy tắc cho chúng chứng minh rất ngắn: $Q^{\mathsf T}$ có cùng định thức với $Q$, nên $(\det Q)^2=\det I=1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc nhân | Sáu ô cỏ, mỗi ô thành hai | Biết con số của cả một dãy cổng dài |
| Đổi thứ tự | Hai bãi cỏ khác hình, đều rộng mười hai | So sánh $AB$ với $BA$ |
| Nghịch đảo | Đi ra gấp sáu, trở về còn một phần sáu | Xem có đường về hay không |
| Số 0 | Tấm cỏ bị ép thành một vạch | Biết là không có ma trận nghịch đảo |
| Dấu | Một tấm gương thấy rễ, hai tấm gương thấy cỏ | Biết cả dãy cổng có lật úp mọi vật không |
| Lũy thừa | Gấp đôi mười lần, cỏ kín từ tường này sang tường kia | Ước lượng một việc lặp lại nhiều lần |
| Giới hạn | Cánh cửa khe hòm thư không có số | Chỉ dùng quy tắc cho ma trận vuông cùng cỡ |

## Thử nghĩ xem

1. Hai ma trận cỡ 4 có $\det A=3$ và $\det B=-2$. Hãy tìm $\det(AB)$, $\det(A^{-1}B)$ và $\det(2A)$.
2. Ma trận của cánh cổng $C$ có ít nhất một số khác $0$, nhưng đi qua cổng hai lần thì mũi tên nào cũng thành $\mathbf 0$. Hỏi $\det C$ bằng bao nhiêu?
3. Oliver tìm trong không gian một cánh cổng mà đi qua hai lần thì mọi mũi tên $\mathbf v$ thành $-\mathbf v$. Có cánh cổng nào như thế không? Còn trong mặt phẳng thì sao?

::: {.answers}
**Lời giải.** 1. $\det(AB)=-6$ và $\det(A^{-1}B)=\frac13\times(-2)=-\frac23$. Trong $2A$, cả bốn cột đều được nhân đôi, nên $\det(2A)=2^4\times3=48$. 2. Đi qua hai lần thì con số là $(\det C)^2=0$, nên $\det C=0$. 3. Trong không gian, cánh cổng $-I$ có số $(-1)^3=-1$. Không có số thực nào bình phương bằng $-1$, nên không có cánh cổng như thế. Trong mặt phẳng, $-I$ có số $(-1)^2=1$, và có một cánh cổng làm được: quay một phần tư vòng, đi hai lần là nửa vòng.
:::

## Ghi chú lịch sử

**Hai người bạn, một buổi họp.** Năm 1812, trong cùng một buổi họp của Viện Hàn lâm Pháp (Institut de France) ở Paris, Augustin-Louis Cauchy và Jacques Binet đều đọc bài về định thức, và cả hai đều có quy tắc nhân. Hai ông là bạn của nhau. Chứng minh của Cauchy tốt hơn, nhưng cũng trong năm ấy Binet tìm ra cách nhân ma trận. Năm 1825, Binet cùng François Arago viết một lá thư phàn nàn rằng học trò của Cauchy biết quá ít toán thực hành. Quy tắc nhân thì đủ thực hành để tính một bãi cỏ.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Jacques Philippe Marie Binet" và "Matrices and determinants", MacTutor.*

**Giấm và máy bay.** Olga Taussky-Todd sinh năm 1906 ở Olomouc. Năm 1916 gia đình bà chuyển đến Linz, nơi cha bà làm giám đốc một nhà máy sản xuất giấm, mứt và nước ngọt, và trước khi vào đại học bà đã làm ở đó suốt một mùa hè. Từ năm 1943 đến năm 1946, bà làm việc về khí động học tại Phòng thí nghiệm Vật lý Quốc gia ở Teddington, nước Anh. Sau này bà kể rằng nhờ công việc ấy bà học được rất nhiều lý thuyết ma trận, và từ đó bà tiếp tục viết về ma trận. Trong những việc như vậy, ma trận này thường nối tiếp ma trận kia, như cánh cổng này nối tiếp cánh cổng kia trong truyện.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Olga Taussky-Todd", MacTutor.*

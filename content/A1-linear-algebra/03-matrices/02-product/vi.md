---
title: Tấm biển trước cửa hàng Edmund
form: 2
quote: "Tôi với anh bạn đồng nghiệp chỉ bất đồng mỗi chuyện ai làm trước. Kết quả đang treo ở cửa sau đấy."
by: "Cỗ máy kéo giãn, phân trần"
---

Ông Edmund cần treo một tấm biển, mà cả cửa hàng chỉ còn đúng một chỗ treo được. Đó là cây trụ gỗ cạnh cửa ra vào, cao lêu nghêu và hẹp đến nỗi con mèo ngồi phía trước là che khuất cả chân trụ. Hình vẽ thì đã có sẵn: một cây nến trên tấm bìa vuông. Ông vẽ lúc đêm khuya, cây nến nằm ngang, vì lúc ấy ông cũng đang nằm nghiêng.

Bìa vuông mà treo lên trụ hẹp thì trông như con tem dán vào cán chổi. Nhưng cô bé Alice và cậu bé Oliver biết trong nhà kho có hai cỗ máy giúp được việc này. Một cỗ kéo giãn mọi hình cho rộng gấp đôi, một cỗ quay mọi hình một phần tư vòng. Cho tấm bìa qua cỗ kéo giãn rồi qua cỗ quay, cây nến sẽ dài ra, rồi đứng dậy.

Các cỗ máy trong kho đứng trên một băng chuyền chạy từ phải sang trái. Không ai biết vì sao ngày xưa người ta lắp như thế, chỉ nghe giáo sư Abel bảo rằng nhờ vậy mà ông đỡ phải giảng rất nhiều. Alice đặt tấm bìa lên đầu bên phải. Ở đầu bên trái, một cây nến cao và thon hiện ra, ngọn lửa ở trên cùng, vừa khít cây trụ, như thể được vẽ riêng cho chỗ này.

![Hình 1. Băng chuyền chạy từ phải sang trái. Tấm bìa gặp cỗ kéo giãn trước, cỗ quay sau.](figs/01-vi.svg)

Việc gì ông Edmund cũng làm hai lần, nên ông xin thêm một tấm biển nữa cho cửa sau. Lần này Alice đứng nhìn hai cái hộp mà nghĩ. Hai cỗ máy, tám ô cửa sổ. Liệu một cỗ máy bốn ô có làm thay được việc của cả hai không?

## Hai mũi tên đi băng chuyền

Truyện trước đã cho ta biết cách đọc một cỗ máy: hai cột của ma trận là chỗ dừng của hai mũi tên ngắn $(1,0)$ và $(0,1)$. Thế là Alice không gửi tấm bìa nữa. Cô gửi hai mũi tên, rồi đứng xem mỗi mũi tên ra sao ở từng trạm.

| Mũi tên | Sau cỗ máy thứ nhất, $S$ | Sau cỗ máy thứ hai, $R$ |
|---|---|---|
| Sang phải một ô, $(1,0)$ | $(2,0)$ | $(0,2)$ |
| Đi lên một ô, $(0,1)$ | $(0,1)$ | $(-1,0)$ |

![Hình 2. Hai mũi tên ngắn ở từng trạm của băng chuyền. Đọc từ phải sang trái.](figs/02-vi.svg)

Cột cuối của bảng cho biết tất cả những gì ta cần. Hai chỗ dừng $(0,2)$ và $(-1,0)$ chính là hai cột của cỗ máy mới. Cỗ máy ấy gọi là **tích** của $R$ và $S$, viết là $RS$:

$$RS=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\begin{pmatrix}2&0\\0&1\end{pmatrix}=\begin{pmatrix}0&-1\\2&0\end{pmatrix}$$

Hãy để ý thứ tự hai chữ cái. Mũi tên $\mathbf x$ luôn đứng bên phải cỗ máy, như trong $S\mathbf x$. Muốn $R$ làm việc tiếp với kết quả ấy thì phải viết $R$ vào bên trái: $R(S\mathbf x)$. Vậy cỗ máy đứng sát mũi tên làm trước, và ta đọc một tích từ phải sang trái, đúng chiều băng chuyền chạy.

Hai ma trận $A$ và $B$ nào cũng theo quy tắc này. Mũi tên thứ nhất dừng ở cột thứ nhất của $B$, rồi $A$ đưa cột ấy đi tiếp. Do đó cột thứ nhất của $AB$ là $A$ nhân với cột thứ nhất của $B$, cột thứ hai là $A$ nhân với cột thứ hai, và cứ thế.

## Oliver đi đường tắt

Oliver thấy cho mũi tên đi băng chuyền chỉ để lấy bốn con số thì lâu la quá. Cậu đặt hai bảng chồng lên nhau rồi nhân từng số với số nằm ngay bên dưới: $0\cdot2$, rồi $-1\cdot0$, rồi $1\cdot0$, rồi $0\cdot1$. Cậu vặn núm theo các kết quả ấy, thả một tấm bìa cũ vào và ra khay đứng chờ.

Trên khay hiện ra một dấu chấm bé tí.

Cả bốn kết quả của cậu đều bằng 0, mà cỗ máy toàn số 0 thì đưa mọi điểm về gốc tọa độ. Nhân hai bảng theo từng ô như thế không phải là bị cấm, có nơi người ta vẫn dùng. Nhưng phép nhân ấy chẳng cho biết gì về hai cỗ máy đứng nối nhau. Một ô của $R$ không chờ con số nằm cùng ô trong $S$. Ô ấy chờ con số mà cỗ máy trước thả vào khe.

Lần thử thứ hai sai một cách thú vị hơn. Oliver khiêng hai cỗ máy thật ra cửa sau, đặt cạnh nhau dưới đất. Quen đọc sách, cậu bắt đầu từ bên trái. Thế là tấm bìa cho cửa sau qua cỗ quay trước, cỗ kéo giãn sau. Hình trên bìa vẫn giống tấm thứ nhất, và vẫn là hai cỗ máy ấy.

![Hình 3. Hai cửa của cửa hàng. Cả hai tấm bìa đều qua đúng hai cỗ máy ấy, nhưng thứ tự khác nhau.](figs/03-vi.svg)

::: {.verse}
**Cây nến và miếng phô mai**

| Nến nằm, kéo trước cho dài,
| Rồi quay cho đứng, treo ngoài trụ hiên.
| Khách qua cứ thấy là liền
| Vào mua nến thắp, trả tiền, xách đi.
|
| Cây sau dựng trước, lạ kỳ!
| Kéo ra mới thấy béo ì một cây.
| Có bà ghé tiệm chiều nay:
| "Phô mai ngon quá, gói ngay một cân!"
|
| Hai bên máy đứng tần ngần:
| Chỉ sai thứ tự một lần mà thôi.
:::

Kéo giãn lúc cây nến đang nằm thì nến dài ra. Kéo giãn lúc nến đã đứng thì lực kéo đi ngang thân, và nến béo ra. Hai mũi tên kể lại chuyện ấy bằng số:

$$SR=\begin{pmatrix}2&0\\0&1\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix}=\begin{pmatrix}0&-2\\1&0\end{pmatrix}$$

Vậy $RS$ và $SR$ là hai cỗ máy khác nhau. Với số thường, $3\cdot5$ và $5\cdot3$ bằng nhau. Với ma trận thì **thứ tự có ý nghĩa**. Cũng có những cặp đổi chỗ thế nào cũng được. Hai phép quay là một cặp như thế, vì góc cộng theo thứ tự nào cũng vậy. Kéo giãn sang ngang và kéo giãn lên cao cũng là một cặp, vì mỗi phép lo một hướng riêng. Ta nói hai ma trận như vậy **giao hoán**. Nhưng đó là gặp may, lần nào cũng phải kiểm tra.

## Hàng, cột và giỏ ăn sáng

Cho mũi tên đi băng chuyền thì dễ hiểu, nhưng gặp bảng lớn thì chậm. Cách tính nhanh nằm ngay trên quầy của ông Edmund. Ông bán hai loại giỏ, và ông biết trong mỗi giỏ có gì, mỗi món nặng bao nhiêu, giá bao nhiêu.

| | Giỏ ăn sáng | Giỏ làm bánh |
|---|---:|---:|
| Hộp trà | 2 | 1 |
| Túi đường | 1 | 2 |
| Bao bột | 1 | 3 |

Bảng này là một ma trận $B$. Đưa vào số giỏ, ta lấy ra số hộp trà, số túi đường và số bao bột. Mấy chiếc cân và bảng giá ở truyện trước là ma trận $A$: đưa vào ba số ấy, lấy ra khối lượng và giá tiền. Đặt nối nhau, chúng đổi thẳng số giỏ thành khối lượng và giá tiền:

$$AB=\begin{pmatrix}1&2&5\\4&3&2\end{pmatrix}\begin{pmatrix}2&1\\1&2\\1&3\end{pmatrix}=\begin{pmatrix}9&20\\13&16\end{pmatrix}$$

Số 20 ở đâu ra? Đó là khối lượng của một giỏ làm bánh. Hộp trà nặng 1 ki-lô-gam, có 1 hộp. Túi đường nặng 2, có 2 túi. Bao bột nặng 5, có 3 bao. Cộng lại được $1\cdot1+2\cdot2+5\cdot3=20$. Ta vừa đi dọc hàng thứ nhất của $A$, vừa đi xuống cột thứ hai của $B$, nhân từng cặp rồi cộng.

![Hình 4. Một phần tử của tích. Đi dọc một hàng của ma trận thứ nhất và đi xuống một cột của ma trận thứ hai.](figs/04-vi.svg)

Phần tử nào cũng tính như vậy: phần tử của $AB$ ở hàng $i$, cột $j$ là **hàng $i$ của $A$ nhân cột $j$ của $B$**. Khối lượng của một giỏ là tổng theo mọi món nằm trong giỏ: hàng của $A$ ghi mỗi món nặng bao nhiêu, cột của $B$ ghi có mấy món.

Câu chuyện này cũng cho biết khi nào thì có tích. Các món đi ra từ $B$ rồi đi vào $A$, nên hai bảng phải nói về cùng ba món. Tính bằng số thì số cột của $A$ phải bằng số hàng của $B$. Ma trận $m\times n$ nhân ma trận $n\times p$ được ma trận $m\times p$, và số $n$ ở giữa biến mất. Lấy bảng $A$ nhân với chính $A$ thì vô nghĩa, vì khe đang chờ trà, đường và bột, không ai nhét khối lượng với giá tiền vào đó được.

![Hình 5. Cỡ của một tích. Thứ đi ra từ B phải đúng là thứ đi vào A.](figs/05-vi.svg)

## Ba cỗ trên băng chuyền

Trên băng chuyền có ba cỗ máy $A$, $B$ và $C$. Ta có thể gộp $B$ với $C$ thành một, hoặc gộp $A$ với $B$. Oliver chờ xem rắc rối, vì cậu vừa được dặn rằng thứ tự có ý nghĩa. Nhưng ở đây không cỗ nào đổi chỗ. Tờ giấy vẫn qua $C$, rồi $B$, rồi $A$, cho dù hai cỗ nào nằm chung một hộp:

$$(AB)C=A(BC)$$

![Hình 6. Hai cách xếp ba cỗ máy vào hộp. Tờ giấy vẫn đi qua ba cỗ máy ấy theo đúng thứ tự ấy.](figs/06-vi.svg)

Vì thế tích của ba ma trận không cần dấu ngoặc. Kết quả như nhau, nhưng công sức thì khác. Nhân hai bảng 1000 hàng 1000 cột, mỗi phần tử tốn 1000 phép nhân, mà có một triệu phần tử, vậy là một tỉ phép nhân. Nhưng nếu chỉ có một mũi tên $\mathbf x$ cần đi qua thì không phải nhân hai bảng làm gì. Tính $B\mathbf x$ tốn một triệu phép nhân, đem $A$ nhân với kết quả tốn thêm một triệu, vậy $A(B\mathbf x)$ chỉ tốn hai triệu.

Có nhiều mũi tên thì ngược lại. Hãy nghĩ đến một con rồng phẳng trong phim hoạt hình. Con rồng ấy có thể có $100\,000$ đỉnh, và mỗi đỉnh phải quay, phải kéo giãn, phải nghiêng, cứ cho là qua năm cỗ máy. Mỗi đỉnh có hai số, mà cỗ máy bốn ô dùng mỗi ô đúng một lần, nên hết 4 phép nhân. Với cả con rồng là $5\cdot4\cdot100\,000=2\,000\,000$ phép.

Bây giờ ta nhân năm ma trận với nhau trước. Phải làm bốn phép nhân ma trận, mỗi lần tính bốn phần tử, mỗi phần tử 2 phép nhân số, vậy hết $4\cdot8=32$. Sau đó mỗi đỉnh chỉ còn qua một cỗ máy, và cả con rồng tốn $32+400\,000=400\,032$ phép. Bức hình nào trong phim cũng phải tính lại một lượt, nên rất đáng công.

Một cỗ máy cũng có thể đứng nhiều lần trên băng chuyền. Khi ấy ta viết lũy thừa: $R^2=RR$ là nửa vòng, còn $R^4$ là trọn một vòng, mọi thứ trở về như cũ. Ma trận không làm gì cả gọi là **ma trận đơn vị** $I$. Trên **đường chéo chính**, tức là từ góc trên bên trái xuống góc dưới bên phải, là các số 1, mọi chỗ khác là số 0, vì mỗi mũi tên ngắn phải dừng đúng nơi xuất phát. Ma trận này đóng vai số 1: $AI=A$ và $IA=A$.

![Hình 7. Các lũy thừa của phép quay một phần tư vòng, đi từ phải sang trái như băng chuyền. Qua bốn lần, tấm bìa trở về như cũ.](figs/07-vi.svg)

Còn một thói quen khi tính với số thường, vào nhà kho là phải bỏ. Tích của hai số bằng 0 thì phải có một số bằng 0. Nhưng hãy xem cỗ máy này. Điểm nào cao 3 ô thì đến nằm trên mặt đất, cách gốc 3 ô về bên phải. Trước đó điểm ấy lệch sang phải mấy ô thì không còn dấu vết:

$$N=\begin{pmatrix}0&1\\0&0\end{pmatrix}\qquad N^2=\begin{pmatrix}0&0\\0&0\end{pmatrix}$$

Qua lần thứ nhất, ngôi nhà chỉ còn là một vạch trên mặt đất. Vạch ấy không có chiều cao, nên qua lần thứ hai thì chẳng còn gì. Vậy mà $N$ đâu có bằng 0. Cũng vì thế ta không được giản ước: từ $AB=AC$ không suy ra được $B=C$, bởi có thể $A$ đã vứt đi đúng cái phần mà $B$ và $C$ khác nhau. Máy $N$ chẳng hạn, chuyển hàng dưới của bảng lên trên và vứt hàng trên cũ đi:

$$N\begin{pmatrix}1&2\\3&4\end{pmatrix}=N\begin{pmatrix}5&6\\3&4\end{pmatrix}=\begin{pmatrix}3&4\\0&0\end{pmatrix}$$

![Hình 8. Ngôi nhà đi qua N hai lần, từ phải sang trái. Lần đầu thành một vạch dài đúng bằng chiều cao ngôi nhà, lần sau thành một điểm.](figs/08-vi.svg)

## Con đường đã đi

![Hình 9. Từ hai cỗ máy trên băng chuyền đến các quy tắc của phép nhân.](figs/09-vi.svg)

Một cỗ máy làm thay được việc của hai cỗ, nhưng phải nhớ cỗ nào làm trước. Cây trụ cửa trước đã có cây nến thon. Cây nến béo treo ở cửa sau đúng một ngày, và từ đó ông Edmund bán thêm phô mai.

::: {.verse}
**Ba cỗ máy cãi nhau**

| Ba cỗ máy cãi nhau:
| "Ghép hai ta trước nhé!"
| "Không, ghép hai cỗ sau!"
| Băng chuyền nghe khe khẽ:
|
| "Ghép cặp nào cũng được,
| Giấy vẫn một đường qua.
| Nhưng đứa nào đổi chỗ,
| Ra gì, đừng hỏi ta!"
:::

Oliver thấy thương tấm bìa đã hóa thành phô mai. Cậu gỡ tấm bìa xuống, chìa vào khay, chỗ mà xưa nay đồ vật chỉ có *đi ra*, rồi hỏi liệu có bắt được cỗ máy trả lại thứ đã nuốt vào hay không. Chuyện đó còn tùy cỗ máy, như ta sẽ thấy.

## Bí mật toán học

> Cho $A$ là ma trận $m\times n$, và $B$ là ma trận $n\times p$ có các cột $\mathbf b_1,\dots,\mathbf b_p$.
>
> **Tích** $AB$ là ma trận $m\times p$ có các cột $A\mathbf b_1,\dots,A\mathbf b_p$. Cỗ máy tích làm việc của $B$ trước rồi việc của $A$ sau: $(AB)\mathbf x=A(B\mathbf x)$.
>
> **Từng phần tử:** $(AB)_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\dots+a_{in}b_{nj}$, tức là hàng $i$ của $A$ nhân cột $j$ của $B$.
>
> **Những quy tắc vẫn đúng,** khi các cỡ khớp nhau: $(AB)C=A(BC)$, $A(B+C)=AB+AC$, $(A+B)C=AC+BC$ và $AI=IA=A$.
>
> **Những quy tắc không còn đúng:** $AB$ và $BA$ thường khác nhau. Từ $AB=0$ không suy ra $A=0$ hoặc $B=0$. Từ $AB=AC$ không suy ra $B=C$.

Ký hiệu $(AB)_{ij}$ là phần tử của $AB$ ở hàng $i$, cột $j$. Muốn cộng hai ma trận cùng cỡ, ta cộng các phần tử ở cùng vị trí. Quy tắc $A(B+C)=AB+AC$ chính là lời hứa ở truyện trước, rằng cỗ máy giữ nguyên phép cộng, áp dụng lần lượt cho từng cột. Số $0$ đứng một mình ở đây chỉ ma trận gồm toàn số 0. Nếu $A$ không vuông thì hai ma trận $I$ ở bên trái và bên phải $A$ có cỡ khác nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $AB$ | Một cỗ máy thay cho hai cỗ trên băng chuyền | Gom nhiều bước vào một ma trận |
| Đọc từ phải sang | Băng chuyền chạy từ phải sang trái | Biết cỗ máy nào làm trước |
| Hàng nhân cột | Khối lượng của giỏ làm bánh | Tính nhanh một phần tử |
| Thứ tự có ý nghĩa | Một cây nến thon và một miếng phô mai | Không đổi chỗ khi chưa kiểm tra |
| Cỡ | Giỏ, các món, khối lượng và giá tiền | Biết tích có tồn tại hay không |
| $(AB)C=A(BC)$ | Ba cỗ máy, hai cỗ nào chung hộp cũng được | Chọn cặp nào đỡ tốn công |
| $N^2=0$ | Ngôi nhà, một vạch, một điểm | Nhớ rằng không được giản ước |

## Thử nghĩ xem

1. Phép trượt $L=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ làm ngôi nhà xiêu đi. Hãy tính $L^2$ và $L^3$. $L^{10}$ sẽ là gì?
2. Cho $A=\begin{pmatrix}1&2\\3&4\end{pmatrix}$ và $B=\begin{pmatrix}2&0\\1&3\end{pmatrix}$. Tính $AB$ và $BA$.
3. Có người đặt 3 giỏ ăn sáng và 2 giỏ làm bánh. Hãy tìm khối lượng và giá tiền theo hai cách: tính số trà, đường, bột trước rồi mới cân và tính tiền, hoặc dùng ngay $AB$.

::: {.answers}
**Đáp án.** 1. Phần tử ở góc trên bên phải đếm số lần trượt: $L^2=\begin{pmatrix}1&2\\0&1\end{pmatrix}$, $L^3=\begin{pmatrix}1&3\\0&1\end{pmatrix}$, còn $L^{10}$ có số 10 ở chỗ ấy. Mỗi lần trượt đẩy mũi tên $(0,1)$ sang phải thêm một ô. 2. $AB=\begin{pmatrix}4&6\\10&12\end{pmatrix}$ và $BA=\begin{pmatrix}2&4\\10&14\end{pmatrix}$, hai kết quả khác nhau. 3. Số món là $B(3,2)=(8,7,9)$ (ở đây ta viết các cột nằm ngang cho gọn), tức là 8 hộp trà, 7 túi đường và 9 bao bột. Đem cân và tính tiền được $A(8,7,9)=(67,71)$. Dùng ngay $AB$: $9\cdot3+20\cdot2=67$ ki-lô-gam và $13\cdot3+16\cdot2=71$ đồng xu.
:::

## Ghi chú lịch sử

**Quy tắc mà Max Born không dứt ra được.** Mùa hè năm 1925, Werner Heisenberg, khi ấy là phụ tá của Max Born, bị dị ứng phấn hoa nên xin nghỉ ra biển. Ông để lại cho Born một bài báo, trong đó những bảng số hình vuông mô tả bên trong nguyên tử được nhân với nhau theo một quy tắc lạ. Về sau Born kể rằng ông cứ nghĩ mãi về quy tắc ấy. Suy nghĩ và mò mẫm suốt một tuần, ông chợt nhớ ra điều từng học ở thầy Rosanes tại Breslau: các bảng kia là ma trận, còn quy tắc kia là phép nhân ma trận. Trong nền vật lý mới này, tích phụ thuộc vào thứ tự, y như trên băng chuyền có cây nến.

*Nguồn: Max Born, "The Statistical Interpretation of Quantum Mechanics", bài giảng Nobel, ngày 11 tháng 12 năm 1954.*

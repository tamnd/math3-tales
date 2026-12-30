---
title: Ngôi làng trong màn hình
form: 2
quote: "Sáng nay cả làng dọn nhà đi chỗ khác. Hướng đông thì vẫn y nguyên."
by: "Con gà chỉ gió trên nóc tháp chuông"
---

Hơn bốn giờ chiều, tháp chuông Làng Mái Đỏ đổ kềnh ra, mà trong làng không một ai hay biết.

Đó là làng của cô bé Alice, và làng nằm trong một màn hình. Màn hình gắn ở mặt trước một cái hộp gỗ có bàn phím, thứ mà ông thợ khóa Edmund nhận về thay tiền hai chiếc chìa và một ổ khóa. Suốt buổi chiều, Alice ngồi gõ vào đó các góc nhà. Mỗi góc là hai con số: bao nhiêu bước sang phải, bao nhiêu bước lên cao, đếm từ chân cột đèn ở giữa làng. Cái hộp tự kẻ những đoạn thẳng nối góc này với góc kia. Rồi Alice đi lấy trà, và Oliver ngồi vào chỗ bàn phím. Cậu vẫn ao ước được xem một ngọn tháp đổ. Trên bàn phím có một cánh cổng tên là *quay một phần tư vòng*, và cậu cho ngọn tháp đi qua.

| Góc của tháp | Trước | Sau |
|---|---|---|
| Chân bên trái | $(2,0)$ | $(0,2)$ |
| Chân bên phải | $(3,0)$ | $(0,3)$ |
| Mép mái bên phải | $(3,4)$ | $(-4,3)$ |
| Đỉnh | $(2{,}5;5)$ | $(-5;2{,}5)$ |
| Mép mái bên trái | $(2,4)$ | $(-4,2)$ |

Tháp nằm ngang ra thật. Có điều nằm tận phía bên kia cột đèn, lơ lửng cách mặt đất hai bước, chẳng có gì đỡ. Con mèo đen Euclid đi một vòng quanh cái hộp rồi ngó ra phía sau.

![Hình 1. Ngôi làng trước và sau. Tháp đã đổ, nhưng lại nằm lơ lửng ở phía bên kia cột đèn.](figs/01-vi.svg)

Cánh cổng đã làm gì ngọn tháp? Và phải làm thế nào để tháp đổ xong thì nằm trên mặt đất?

## Chỉ cần các góc

Oliver không hề đụng đến một viên gạch. Cậu chỉ đưa năm cặp số qua một cánh cổng tuyến tính. Cổng tuyến tính đưa các điểm thẳng hàng tới các điểm thẳng hàng, hoặc ép tất cả vào một chấm. Vì vậy chỉ cần đưa các góc qua cổng, rồi sang phía bên kia thì kẻ lại các đoạn thẳng. Một bức tường có nhiều điểm đến mức không ai gõ hết được, nhưng cái hộp chỉ cần hai đầu.

Mỗi cánh cổng trong hộp có một ma trận, như ở chỗ ông Edmund: cột thứ nhất cho biết $(1,0)$ tới đâu, cột thứ hai cho biết $(0,1)$ tới đâu. Khi quay một phần tư vòng ngược chiều kim đồng hồ, mũi tên chỉ sang phải thành mũi tên chỉ lên, còn mũi tên chỉ lên thành mũi tên chỉ sang trái.

$$R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$$

Vậy góc $(3,4)$ tới $3(0,1)+4(-1,0)=(-4,3)$. Với góc quay $\theta$ bất kỳ cũng làm như thế. Mũi tên chỉ sang phải dài $1$. Sau khi quay một góc $\theta$, số bước sang phải của mũi tên được gọi là $\cos\theta$, số bước lên được gọi là $\sin\theta$. Ta có cột thứ nhất. Mũi tên chỉ lên bao giờ cũng đi trước thêm một phần tư vòng. Mà một phần tư vòng làm gì thì ta vừa thấy: đưa $(3,4)$ tới $(-4,3)$, và đưa $(a,b)$ bất kỳ tới $(-b,a)$. Vậy cột thứ hai là $(-\sin\theta,\cos\theta)$.

Trên bàn phím còn nhiều phím khác. Alice đã thử tất cả với một ngôi nhà nhỏ.

| Cổng | Ma trận | Ngôi nhà ra sao |
|---|---|---|
| Quay | $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ | Nằm ngang ra |
| Kéo giãn | $\begin{pmatrix}2&0\\0&1\end{pmatrix}$ | Rộng gấp đôi |
| Xô nghiêng (sách gọi là phép trượt) | $\begin{pmatrix}1&1\\0&1\end{pmatrix}$ | Điểm cao bao nhiêu thì xê sang phải bấy nhiêu |
| Soi gương | $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$ | Phải trái đổi chỗ |
| Ép bẹp | $\begin{pmatrix}1&0\\0&0\end{pmatrix}$ | Chỉ còn một vạch trên mặt đất |

![Hình 2. Cùng một ngôi nhà nhỏ sau từng cánh cổng. Nhà vẽ nét đứt là nhà lúc đi vào.](figs/02-vi.svg)

Không cánh cổng nào kiểu này uốn cong được một bức tường, vì đường thẳng đi qua vẫn là đường thẳng. Muốn có tháp tròn, Alice phải gõ vào thật nhiều bức tường ngắn.

::: {.verse}
**Tháp chuông đổ**

| Tháp nằm ngang lơ lửng,
| Chẳng một ai kêu la.
| Làng chỉ toàn con số,
| Nào có ai trong nhà.
|
| Cho quay ngược trở lại,
| Tháp đứng thẳng như thường.
| Ấm trà còn nóng hổi,
| Chẳng ai phải khiêng tường.
:::

## Nhiều cổng, một ma trận

Alice bưng trà về, nhìn màn hình, rồi quay ngọn tháp trở lại. Cô không mắng Oliver. Cô đang mải nghĩ xem dùng liền hai cánh cổng thì sẽ ra sao.

Oliver cho rằng thứ tự nào cũng thế, như cho đường trước hay cho sữa trước vào cốc trà. Alice để cậu thử. Kéo giãn trước, quay sau: $(3,4)$ tới $(6,4)$, rồi tới $(-4,6)$. Tháp nằm ngang và dày gấp đôi. Quay trước, kéo giãn sau: $(3,4)$ tới $(-4,3)$, rồi tới $(-8,3)$. Tháp nằm ngang và dài gấp đôi. Cổng kéo giãn lúc nào cũng kéo theo chiều ngang. Chiều ngang của tháp là bề dày hay chiều dài thì còn tùy trước đó đã làm gì.

![Hình 3. Hàng trên: kéo giãn trước, quay sau. Hàng dưới: quay trước, kéo giãn sau.](figs/03-vi.svg)

Hai cánh cổng nối nhau là một cánh cổng, và ma trận của cổng chung là tích của hai ma trận. Cổng nào qua trước thì đứng bên phải. Trong truyện này, $S$ là cổng kéo giãn, và ta có

$$RS=\begin{pmatrix}0&-1\\2&0\end{pmatrix}\qquad\text{và}\qquad SR=\begin{pmatrix}0&-2\\1&0\end{pmatrix}$$

Nhờ thế mà cái hộp chạy nhanh. Giả sử một ngôi làng có một triệu góc và phải qua mười cánh cổng. Cái hộp không nhân ma trận mười triệu lần. Mười ma trận được nhân gộp thành một, rồi ma trận ấy được dùng một triệu lần.

Quay rồi thì quay trả lại được, kéo giãn rồi cũng co về được. Oliver tin rằng cổng nào cũng thế. Cậu ép bẹp ngọn tháp, rồi bấm lần lượt hết các phím còn lại để gọi tháp về. Nhưng cổng ép bẹp đưa cả hai góc $(3,0)$ và $(3,4)$ tới cùng một chỗ là $(3,0)$. Đứng ở phía bên kia, không ai biết được đó vốn là góc nào. Mọi mũi tên dựng đứng đều nằm trong hạt nhân. Thế là Oliver phải ngồi gõ lại cả ngọn tháp.

## Cột đèn và cỗ bài

Bây giờ Alice muốn dời cả làng sang phải ba bước và lên cao một bước, để lấy chỗ đào ao. Cô tìm mãi không thấy cánh cổng nào làm được. Chân cột đèn ở $(0,0)$, tức là **gốc tọa độ**, mà ma trận nào cũng đưa $(0,0)$ tới $(0,0)$. Cứ quay, cứ kéo, cứ xô nghiêng tùy thích: bóng đèn có thể nghiêng ngả, chứ chân cột đèn vẫn ở nguyên chỗ cũ. Phép dời chỗ này, sách toán gọi là **phép tịnh tiến**, không tuyến tính. Cánh cổng đỏ của ông Edmund cũng thế, cũng không để yên số $0$.

Cũng có thể qua mỗi cổng lại cộng thêm số ba và số một bằng tay. Nhưng như vậy thì không nhân gộp mười cánh cổng thành một ma trận được nữa. Mỗi bước, cái hộp phải giữ một ma trận và một mẩu giấy ghi thêm bên cạnh.

Người gỡ được chuyện này là ông Edmund, và ông gỡ bằng một cỗ bài trong suốt. Ông đặt một lá xuống bàn, đánh số $0$. Lá chồng lên trên là số $1$, rồi đến số $2$. "Cháu vẽ làng lên lá số một đi," ông bảo, "rồi ta xô cho cỗ bài lệch đi."

Ông xô khéo đến mức lá nào cũng lệch sang phải ba bước và lên một bước so với lá ngay dưới nó. Lá $0$ nằm yên. Lá $1$ dời đi $(3,1)$, lá $2$ dời gấp đôi. Với cả cỗ bài thì đây là xô nghiêng, số của lá bài đóng vai độ cao, mà xô nghiêng thì tuyến tính. Điểm không dời được thì nằm ở lá $0$, bên dưới ngôi làng. Trên lá $1$ mọi thứ đều dời đi, và dời đi như nhau, kể cả chân cột đèn.

![Hình 4. Cỗ bài trước và sau khi xô. Lá 0 nằm yên, còn làng trên lá 1 dời đi cùng với cột đèn.](figs/04-vi.svg)

Vậy mỗi vị trí có thêm con số thứ ba, là số của lá bài. Vị trí $(x,y)$ được viết là $(x,y,1)$. Đó là **tọa độ thuần nhất** của vị trí ấy, và giờ thì phép tịnh tiến cũng có ma trận.

$$\begin{pmatrix}1&0&3\\0&1&1\\0&0&1\end{pmatrix}\begin{pmatrix}x\\y\\1\end{pmatrix}=\begin{pmatrix}x+3\\y+1\\1\end{pmatrix}$$

Các cổng cũ cũng xếp vừa vào cỗ bài. Bốn con số của cổng đứng ở góc trên bên trái, phép tịnh tiến đứng ở góc trên bên phải, còn hàng dưới luôn là $0\ 0\ 1$ để ngôi làng ở lại trên lá $1$. Ánh xạ tuyến tính rồi đến tịnh tiến, cả hai gộp lại gọi là **ánh xạ afin**. Từ đây ánh xạ afin nào của mặt phẳng cũng có ma trận, và bao nhiêu ma trận cũng nhân gộp thành một được.

Thế trên lá $0$ thì vẽ gì? Trên nóc tháp có con gà chỉ gió đang chỉ về hướng đông, tức hướng $(1,0)$. Dời làng đi thì tháp đứng chỗ khác, nhưng con gà vẫn chỉ về hướng đông. Xô cỗ bài thì trên lá $0$ không có gì xê dịch, nên hướng thuộc về lá này: $(1,0,0)$ vẫn là $(1,0,0)$. Quay thì khác. Lúc tháp đổ, con gà quay mỏ lên trời, vì quay một phần tư vòng đưa $(1,0,0)$ tới $(0,1,0)$. Bốn con số ở góc trên bên trái tác động cả lên lá $0$, nên đổi được hướng. Hai con số của phép tịnh tiến thì không.

Số thứ ba bằng $1$ thì đó là một vị trí, bằng $0$ thì đó là một hướng. Điều này khớp với phép trừ. Đường đi từ vị trí $(2,0,1)$ đến vị trí $(3,4,1)$ là hiệu $(1,4,0)$, và đó là một hướng.

## Tháp đổ lần nữa

Giờ Alice hiểu ra chuyện lúc bốn giờ sai ở đâu. Cánh cổng quay mọi thứ quanh chân cột đèn, vì đó là nơi duy nhất đứng yên. Còn tháp muốn đổ cho đúng thì phải đổ quanh chân tháp, là $(2,0)$. Cô bèn dời làng cho chân tháp vào đúng gốc tọa độ, quay ngọn tháp, rồi dời tất cả trở lại.

![Hình 5. Dời chân tháp về gốc tọa độ, quay, rồi dời trở lại.](figs/05-vi.svg)

Đó là ba ma trận, và chúng nhân lại thành một:

$$\begin{pmatrix}1&0&2\\0&1&0\\0&0&1\end{pmatrix}\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}\begin{pmatrix}1&0&-2\\0&1&0\\0&0&1\end{pmatrix}=\begin{pmatrix}0&-1&2\\1&0&-2\\0&0&1\end{pmatrix}$$

Chân tháp $(2,0,1)$ tới $(2,0,1)$, tức là không nhúc nhích. Mép mái $(2,4,1)$ tới $(-2,0,1)$, nằm sát mặt đất. Lần này tháp đổ mới ra đổ. Tháp đổ trúng cột đèn, và Oliver khoái lắm.

## Hai cột đèn và một tấm kính

Cho đến lúc này ngôi làng vẫn phẳng như tờ giấy. Alice cho mỗi góc thêm một con số nữa là độ sâu: góc ấy ở cách mắt bao nhiêu bước về phía trước. Kể cả số $1$ dành cho vị trí, mỗi góc bây giờ là $(x,y,z,1)$. Màn hình phải cho thấy những gì mắt nhìn được qua một tấm kính dựng trước mắt hai bước.

Hai cột đèn, cùng cao $2$ bước, đứng cách mắt $4$ bước và $8$ bước. Hãy nhìn một cột từ bên cạnh. Mắt, chân cột và đỉnh cột làm thành một tam giác, và tấm kính cắt ra ở đó một tam giác nhỏ có cùng hình dạng. Chiều cao trên kính so với $2$ cũng bằng chiều cao cột đèn so với độ sâu của cột. Vậy trên kính, cột gần cao $2\cdot\frac24=1$ bước, cột xa cao $2\cdot\frac28=\frac12$ bước. Cột xa đứng xa gấp đôi và trông cao bằng một nửa.

![Hình 6. Nhìn từ bên cạnh. Trên kính, cột đèn xa chỉ cao bằng nửa cột gần.](figs/06-vi.svg)

Vậy góc $(x,y,z)$ hiện ra ở $\left(\frac{2x}{z},\frac{2y}{z}\right)$. Phép này không tuyến tính, cũng không afin: nhân đôi cả ba con số thì vẫn được đúng cái chấm ấy trên kính, chứ không phải một chấm xa gấp đôi. Không ma trận nào chia cho $z$ được. Nhưng ma trận có thể dọn sẵn mọi thứ cho phép chia. Đây là đỉnh cột gần, nếu cột đứng lệch sang phải một bước.

$$\begin{pmatrix}2&0&0&0\\0&2&0&0\\0&0&1&0\end{pmatrix}\begin{pmatrix}1\\2\\4\\1\end{pmatrix}=\begin{pmatrix}2\\4\\4\end{pmatrix}$$

Con số cuối cùng đi ra là độ sâu, và đến bước chót thì cái hộp chia cho số ấy: $\left(\frac24,\frac44\right)=\left(\frac12,1\right)$. Độ sâu phải lớn hơn $0$. Góc nằm sau lưng người nhìn sẽ hiện lộn ngược trên kính, nên cái hộp bỏ những góc ấy ra.

## Con đường đã đi

![Hình 7. Từ các góc nhà đến tấm kính.](figs/07-vi.svg)

Một bộ phim có thành phố và tàu vũ trụ cũng làm như cái hộp của Alice, chỉ có điều nhiều góc hơn hẳn. Người ta quay, dời, nhìn qua tấm kính bằng những ma trận như thế này, rồi chia ở bước cuối.

::: {.verse}
**Cột đèn**

| Quay rồi lại kéo, lại xô,
| Chân đèn cứ đúng chỗ cô vẽ vào.
| Vẽ lên lá một xem sao:
| Cỗ bài vừa lệch, đèn nào đứng yên?
| Con gà chỉ gió ngồi trên
| Dời theo cả xóm, chẳng quên hướng đông.
:::

Tối đến, Alice sơn đỏ các bức tường trên màn hình, và cái hộp báo cô dùng hết bao nhiêu sơn. Ngôi nhà bị xô nghiêng tốn đúng bằng lúc trước. Ngôi nhà bị kéo giãn tốn gấp đôi, còn ngôi nhà bị ép bẹp thì chẳng tốn giọt nào. Alice nhìn lại các ma trận. Mỗi ma trận có bốn con số, và không con số nào nói gì về sơn. Làm sao nhìn vào bốn số ấy mà biết cánh cổng làm bức tường rộng ra hay hẹp đi bao nhiêu lần?

## Bí mật toán học

> **Hình phẳng.** Muốn cho một hình đi qua cổng của ma trận $2\times2$, ta đưa từng góc của hình qua cổng. Gốc tọa độ luôn đứng yên. Phép quay góc $\theta$ có ma trận $\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}$. Nếu qua $A$ trước rồi đến $B$ thì ma trận là $BA$.
>
> **Tọa độ thuần nhất.** Vị trí $\mathbf v$ viết là $(\mathbf v,1)$, hướng $\mathbf v$ viết là $(\mathbf v,0)$. Bộ số $(\mathbf y,w)$ với $w\neq0$ chỉ vị trí $\mathbf y/w$.
>
> **Ánh xạ afin.** Ánh xạ $\mathbf v\mapsto A\mathbf v+\mathbf t$ có ma trận $\begin{pmatrix}A&\mathbf t\\\mathbf 0&1\end{pmatrix}$. Tích của hai ma trận như thế ứng với việc làm ánh xạ này rồi đến ánh xạ kia.
>
> **Phối cảnh.** Mắt ở gốc tọa độ, tấm kính ở độ sâu $d$ thì điểm $(x,y,z)$ với $z>0$ hiện ra ở $\left(\frac{dx}{z},\frac{dy}{z}\right)$. Ma trận cho $(dx,dy,z)$, sau đó mới chia cho $z$.

Trong ma trận lớn, $A$ là khối bốn con số, $\mathbf t$ là cột của phép tịnh tiến, còn $\mathbf 0$ là một hàng gồm hai số $0$. Dấu $\mapsto$ đọc là "tới".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỉ cần các góc | Năm góc tháp, rồi kẻ lại các đoạn thẳng | Đưa cả bức hình qua cổng bằng vài con số |
| Tích các cổng | Mười ma trận nhân gộp thành một | Nhiều bước mà chỉ tốn công một bước |
| Không có lối về | Hai góc rơi vào cùng một chấm | Biết việc gì không gỡ lại được |
| Tọa độ thuần nhất | Ngôi làng trên lá 1 của cỗ bài bị xô nghiêng | Tịnh tiến cũng bằng ma trận |
| Số thứ ba bằng $0$ | Con gà chỉ gió vẫn chỉ hướng cũ | Phân biệt hướng với vị trí |
| Quay quanh một chỗ | Dời chân tháp về gốc tọa độ, quay, dời trở lại | Quay quanh một điểm bất kỳ |
| Phối cảnh | Hai cột đèn sau tấm kính | Vẽ chiều sâu trên màn hình phẳng |

## Thử nghĩ xem

1. Cho góc $(3,4)$ đi hai lần qua cổng xô nghiêng. Ma trận nào làm cả hai bước một lượt?
2. Quay nửa vòng quanh vị trí $(1,2)$: ma trận nào làm việc ấy, và $(3,2)$ tới đâu?
3. Bộ số $(6,9,3)$ chỉ vị trí nào của mặt phẳng? Vì sao $(6,9,0)$ không chỉ vị trí nào cả?

::: {.answers}
**Lời giải.** 1. $(3,4)$ tới $(7,4)$ rồi tới $(11,4)$. Tích là $\begin{pmatrix}1&2\\0&1\end{pmatrix}$, và $3+2\cdot4=11$. 2. Dời đi $(-1,-2)$, đổi dấu cả hai con số, rồi dời trở lại. Kết quả là $\begin{pmatrix}-1&0&2\\0&-1&4\\0&0&1\end{pmatrix}$. Vậy $(3,2)$ tới $(-3+2,-2+4)=(-1,2)$, ở bên trái $(1,2)$ và cách $(1,2)$ đúng bằng khoảng cách lúc còn ở bên phải. Vị trí $(1,2)$ đứng yên. 3. Bộ số ấy chỉ vị trí $(2,3)$, vì ta chia cho $3$. Không chia cho $0$ được. Bộ số $(6,9,0)$ chỉ hướng của mũi tên $(6,9)$.
:::

## Ghi chú lịch sử

**Nhà thiên văn vắng học trò.** August Ferdinand Möbius giữ ghế giáo sư thiên văn ở Leipzig. Có vẻ ông giảng bài không hay, nên phải thông báo rằng lớp của ông không lấy tiền thì sinh viên mới thấy đáng học. Năm 1827, ông in cuốn *Der barycentrische Calcul*, viết về hình học bằng con số. Trong sách, ông đưa ra tọa độ thuần nhất và bàn về các phép biến hình, trong đó có các phép biến hình xạ ảnh, là loại ta vừa cần cho tấm kính. Con số thêm vào của ông có trước mọi màn hình rất lâu.

*Nguồn: J. J. O'Connor và E. F. Robertson, "August Ferdinand Möbius", kho tư liệu lịch sử toán học MacTutor.*

**Chiếc ấm trà mua ở cửa hàng bách hóa.** Năm 1975, Martin Newell ở Đại học Utah lấy một chiếc ấm trà làm mẫu để lập một bộ tọa độ. Đó là chiếc ấm Melitta ông mua trong một cửa hàng bách hóa. Những tọa độ đầu tiên ông tự tay tìm trên giấy kẻ ô, rồi từ các con số ấy, một chiếc ấm bằng khung dây hiện lên màn hình. Suốt 20 năm, giới lập trình dùng chiếc ấm này để thử ánh sáng, bóng đổ và màu sắc. Cũng như tháp chuông của Alice, chiếc ấm đã thành một loạt tọa độ, muốn quay hay kéo giãn thế nào cũng được.

*Nguồn: "The Utah Teapot", triển lãm trực tuyến Revolution, Bảo tàng Lịch sử Máy tính, computerhistory.org.*

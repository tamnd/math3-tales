---
title: Xưởng thực hành trong nhà kho
form: 2
quote: "Đậu đã đếm rồi. Xin đừng đem nấu từng hạt một."
by: "Trên nắp hộp đậu"
---

Sáng hôm sau buổi đọc di chúc, nhà kho vắng người. Ba người cháu đi gom cỏ khô, lần này thì đi cùng nhau, còn bà công chứng viên đang ngủ với chiếc đồng hồ báo thức dưới gối. Trên sân đập lúa có cái bánh xe ba ô cửa sổ. Bên cạnh là một hộp đậu khô, một tờ giấy và tấm bưu thiếp ghi con số khổng lồ. Món nào cũng được sờ vào.

## Phòng thí nghiệm

### 1. Ba ô cửa sổ và một tay quay

Bánh xe sửa dần một cặp sai cho đến khi nó đúng. Ô thứ nhất là cạnh $x$ của thửa ruộng lớn, ô thứ hai là cạnh $y$ của các thửa ruộng nhỏ, ô thứ ba là độ lệch $x^2-dy^2$. Bạn đặt tay quay ở một số $m$ rồi kéo. Bánh xe nhân cặp số với $(m;\ 1)$ rồi chia cho độ lệch cũ. Nếu không ra số nguyên thì nó kẹt. Trong hình, các số của tay quay được xếp thành một hàng, để ba ô có chỗ cho những con số dài.

Mách nhỏ: chỉ cần thử ô thứ hai. Nếu $x+ym$ là bội của độ lệch thì bánh xe quay, nếu không thì nó kẹt.

::: {.play #three-windows}
![](figs/01-vi.svg)

**Bạn có đưa được số 1 vào ô thứ ba không, và mất mấy lượt?** Trước khi bắt đầu, hãy nói xem với mười ba thửa ruộng bạn đoán là mấy lượt.

Không có máy thì làm trên giấy. Viết thành một hàng các số ban đầu của mười ba thửa ruộng: $4$, $1$, $3$. Chọn một số $m$ sao cho $4+1\cdot m$ là bội của $3$. Hàng tiếp theo là $(4m+13)/3$, $(4+m)/3$ và $(m^2-13)/3$. Từ hàng mới lại làm như thế: tính $xm+13y$ và $x+ym$, cả hai chia cho độ lệch cũ bỏ dấu, rồi $m^2-13$ chia cho độ lệch cũ có giữ dấu. Khi số thứ ba là $1$ thì dừng.
:::

Thử xong hãy đọc tiếp. Đây là hai cách đi cho mười ba thửa ruộng. Bên trái, lần nào tay quay cũng đặt ở chỗ dùng được gần căn bậc hai của $13$ nhất, căn ấy khoảng $3{,}6$. Bên phải, có người đãng trí, lượt đầu đặt ở $5$ chứ không phải ở $2$.

| Lượt | Tay quay | Ba ô cửa sổ | Tay quay | Ba ô cửa sổ |
|---:|---:|---|---:|---|
| đầu | | 4; 1; 3 | | 4; 1; 3 |
| 1 | 2 | 7; 2; −3 | 5 | 11; 3; 4 |
| 2 | 4 | 18; 5; −1 | 3 | 18; 5; −1 |
| 3 | 4 | 137; 38; −3 | 3 | 119; 33; 4 |
| 4 | 2 | 256; 71; 3 | 5 | 256; 71; 3 |
| 5 | 4 | 649; 180; 1 | 4 | 649; 180; 1 |

Người đãng trí cũng tới nơi, mà không hề chậm hơn. Chọn chỗ tốt thứ nhì thì chỉ đi vòng qua một cặp khác thôi. Với tay quay từ $1$ đến $20$, không cách nào cần ít hơn năm lượt, máy tính đã thử hết. Nhưng nếu cứ đặt tay quay xa căn bậc hai, số thứ ba sẽ lớn lên, các chỗ dùng được cách nhau rất xa, và có khi trên tay quay không còn chỗ nào nữa. Vậy quy tắc "gần căn" là để bạn khỏi đi lạc.

Với sáu mươi mốt thửa ruộng, tay quay lần lượt chỉ $7$, $9$, $6$, $9$, $7$, $8$, $8$, $7$, $9$, $6$, $9$, $7$, $8$. Đủ mười ba lượt, và cuối cùng con số khổng lồ hiện trong ô. Ở đây cũng không có cách nào nhanh hơn.

### 2. Hai hình vuông ở hai góc

Cần có năm mươi hạt đậu và một tờ giấy kẻ ô. Vẽ một hình vuông $7$ nhân $7$ ô. Xếp một hình vuông đậu $5$ nhân $5$ vào góc trên bên trái, mỗi ô một hạt, rồi xếp hình vuông thứ hai cũng lớn như thế vào góc dưới bên phải. Ở giữa hai hình chồng lên nhau, và ô nào thuộc cả hai hình thì có hai hạt. Trước khi xếp, hãy đoán: số ô có hai hạt nhiều hơn, hay số ô trống nhiều hơn?

![Hình 1. Hai hình vuông 5 nhân 5 ở hai góc của hình vuông 7 nhân 7. Ở giữa mỗi ô có hai hạt, còn hai góc kia để trống.](figs/02-vi.svg)

Ở giữa có $9$ ô hai hạt. Ở hai góc còn lại có $4$ ô trống và $4$ ô trống nữa. Vậy là dư một hạt, và phải thế, vì $25+25$ hơn $49$ đúng một.

Nhưng bây giờ hãy chỉ nhìn những chỗ không vừa. Một hình vuông $3$ nhân $3$ và hai hình vuông $2$ nhân $2$: lại là một hình vuông lớn với hai hình nhỏ bằng nhau, và hình lớn hơn hai hình nhỏ gộp lại một ô. Cặp $(7;\ 5)$ có độ lệch $-1$ chứa sẵn trong mình cặp nhỏ hơn là $(3;\ 2)$, độ lệch $1$. Làm lại như thế với hình $3$ nhân $3$ và hai hình vuông $2$ nhân $2$, ta được $(1;\ 1)$, độ lệch $-1$.

Cũng có thể đi ngược lên. Nếu phần hai hạt ở giữa có cạnh $x$ và mỗi góc trống có cạnh $y$, thì hình vuông nhỏ có cạnh $x+y$ và hình vuông lớn có cạnh $x+2y$. Cứ thế, các cặp cho hai thửa ruộng sinh ra nhau: $(1;\ 1)$, $(3;\ 2)$, $(7;\ 5)$, $(17;\ 12)$, $(41;\ 29)$, $(99;\ 70)$. Mỗi bước, độ lệch chỉ đổi dấu. Đây chính là lễ cưới với $(1;\ 1)$, có điều lần này ta sờ được bằng tay.

### 3. Tờ giấy biết số bảy mươi

Cần có hai tờ giấy A4. Gấp một góc của tờ thứ nhất sao cho cạnh ngắn nằm trùng lên cạnh dài. Nếp gấp là đường chéo của một hình vuông. Mở tờ giấy ra, đặt nếp gấp dọc theo cạnh dài của tờ thứ hai. Cái nào dài hơn?

![Hình 2. Nếp gấp trên tờ thứ nhất và cạnh dài của tờ thứ hai. Mắt không thấy khác nhau.](figs/03-vi.svg)

Bạn sẽ không thấy khác, thế mà vẫn có khác. Tờ A4 rộng $210$ mi-li-mét và dài $297$ mi-li-mét, mà $297/210$ là $99/70$. Nó đây rồi, cặp thứ ba của hai thửa ruộng: $99^2$ là $9801$, còn $2\cdot70^2$ là $9800$. Nếp gấp dài $210\sqrt2$, khoảng $296{,}985$ mi-li-mét. Nó thiếu $0{,}015$ mi-li-mét, chưa bằng bề dày của tờ giấy.

Vì sao tờ giấy lại như thế? Cắt đôi ở giữa, nó phải cho hai tờ có cùng hình dáng. Khi đó tỉ số của cạnh dài với cạnh ngắn phải bằng tỉ số của cạnh ngắn với nửa cạnh dài, và chỉ $\sqrt2$ mới làm được. Không có số mi-li-mét nguyên nào đúng hẳn như vậy. Vì thế người ta cần một cặp số lệch ít nhất có thể, và phương trình Pell làm ra những cặp như thế.

## Câu đố

Ba câu đầu cần một cây bút chì. Đến hai câu cuối thì nên có thêm cái gì để ăn.

1. Đáp số nhỏ nhất cho $10$, $26$ và $37$ thửa ruộng tìm được mà không phải dò. Bằng cách nào? Hãy xem ngay dưới mỗi số ấy là số chính phương nào.
2. Với mười hai thửa ruộng, đáp số nhỏ nhất là $(7;\ 2)$. Hãy tìm hai đáp số tiếp theo.
3. Các nhà trên một con phố đánh số $1,2,3$, cứ thế đến cuối phố. Có người nhận ra rằng tổng các số nhà bên trái nhà mình bằng tổng các số nhà bên phải. Người ấy ở nhà số $6$, và phố có $8$ nhà. Con phố dài hơn tiếp theo có một nhà như vậy là phố nào?
4. Tam giác vuông có ba cạnh $3$, $4$, $5$ có hai cạnh ngắn hơn kém nhau $1$. Hãy tìm hai tam giác tiếp theo có cạnh nguyên như thế.
5. Nếu $x^2-dy^2=1$ thì $x/y$ gần $\sqrt d$ đến mức nào? Hãy thử với $99/70$. Cặp $1\,766\,319\,049$ và $226\,153\,980$ cho căn bậc hai của $61$ đúng đến bao nhiêu chữ số sau dấu phẩy?
6. Một câu đố nhỏ của Mặt Trời: bò trắng đông bằng một nửa số bò đen cộng toàn bộ bò nâu. Bò đen đông bằng một phần ba số bò trắng cộng toàn bộ bò nâu. Đàn nhỏ nhất có bao nhiêu con? Còn đàn nhỏ nhất mà bò trắng và bò đen gộp lại xếp được thành hình vuông?
7. Chứng tỏ rằng với năm thửa ruộng, độ lệch không bao giờ là $2$, $-2$, $3$ hay $-3$.
8. Với bảy thửa ruộng, có hai cặp khác nhau cùng độ lệch $2$ là $(3;\ 1)$ và $(45;\ 17)$. Hãy nhân cặp sau với hình trong gương của cặp trước rồi chia cho $2$. Bạn được gì? Giả sử hai cặp có cùng độ lệch $k$, hai cạnh lớn chia $k$ có cùng số dư, hai cạnh nhỏ cũng vậy. Vì sao khi ấy cách này luôn dùng được?

::: {.answers}
**Lời giải.**

1. Các số ấy là $3^2+1$, $5^2+1$ và $6^2+1$, nên $(3;\ 1)$, $(5;\ 1)$ và $(6;\ 1)$ có độ lệch $-1$. Bình phương của chúng có độ lệch $1$: $(19;\ 6)$, $(51;\ 10)$ và $(73;\ 12)$. Nói chung, $d=c^2+1$ có đáp số $(2c^2+1;\ 2c)$. Đó là đáp số nhỏ nhất, vì với $d$ như thế, một vòng của ngọn tháp chỉ có một tầng.
2. $(7+2\sqrt{12})^2=97+28\sqrt{12}$. Cặp tiếp theo bằng $14$ lần cặp vừa rồi bớt đi cặp trước nó: $(14\cdot97-7;\ 14\cdot28-2)=(1351;\ 390)$.
3. Gọi số nhà của người ấy là $n$ và số nhà trên phố là $m$. Tổng của tất cả các số bằng $n$ cộng hai lần tổng bên trái, tức là $n+n(n-1)=n^2$. Vậy $n^2$ cũng bằng $1+2+\cdots+m$, và đây chính là cái sàn nhảy vừa vuông vừa tam giác. Sau $36$ là $1225$, vậy đó là nhà số $35$ trên con phố có $49$ nhà.
4. Gọi hai cạnh ngắn là $a$ và $a+1$, cạnh dài là $c$. Khi đó $(2a+1)^2-2c^2=-1$. Các cặp có độ lệch $-1$ là $(7;\ 5)$, $(41;\ 29)$ và $(239;\ 169)$. Chúng cho $3,4,5$, rồi $20,21,29$, rồi $119,120,169$.
5. Từ $(x-y\sqrt d)(x+y\sqrt d)=1$ suy ra $x/y$ lớn hơn $\sqrt d$ đúng $1/(y\,(x+y\sqrt d))$. Với $99/70$, số ấy khoảng $1/(70\cdot198)=1/13\,860$, tức $0{,}00007$. Với cặp số khổng lồ, nó hơn $10^{-18}$ một chút, nên đúng $17$ chữ số sau dấu phẩy.
6. Gọi $w$, $b$ và $z$ là số bò trắng, đen và nâu. Từ $w=\frac b2+z$ và $b=\frac w3+z$ suy ra $w=\frac95z$ và $b=\frac85z$. Đàn nhỏ nhất có $9$, $8$ và $5$ con, tổng cộng $22$. Trắng và đen gộp lại là $17$, một số nguyên tố, nên muốn thành hình vuông thì phải lấy cả đàn gấp $17$ lần: $374$ con.
7. Một số chính phương chia $5$ chỉ có thể dư $0$, $1$ hoặc $4$. Độ lệch $x^2-5y^2$ có cùng số dư với $x^2$. Nhưng $2$ và $-3$ thì dư $2$, còn $3$ và $-2$ thì dư $3$.
8. Tích là $(45\cdot3-7\cdot17\cdot1;\ 17\cdot3-45\cdot1)=(16;\ 6)$, và một nửa của nó là $(8;\ 3)$, đáp số nhỏ nhất. Nói chung, tích của hai độ lệch là $k^2$. Cạnh lớn $x_1x_2-dy_1y_2$ có cùng số dư với $x_1^2-dy_1^2=k$, nên chia hết cho $k$. Cạnh nhỏ có cùng số dư với $x_1y_1-x_1y_1=0$, nên cũng chia hết. Vậy chia được cả hai cho $k$, và độ lệch thành $k^2/k^2=1$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| $x^2-dy^2=1$ có đáp số không? | Có, có vô số, nếu $d>0$ không phải số chính phương | Nếu $d$ là số chính phương thì chỉ có đáp số tầm thường |
| Tìm đáp số nhỏ nhất bằng cách nào? | Leo ngọn tháp của $\sqrt d$, hoặc quay bánh xe | Nó có thể khổng lồ, dù $d$ nhỏ |
| Làm sao có hết mọi đáp số? | Lấy các lũy thừa của đáp số nhỏ nhất | Hạt giống khác thì bỏ sót |
| Hai cặp sinh ra cặp thứ ba thế nào? | Nhân các số $x+y\sqrt d$, các độ lệch cũng nhân với nhau | Hai cặp phải có cùng $d$ |
| Còn thiếu một thì sao? | Có đáp số khi và chỉ khi chu kỳ lẻ | Số dư chỉ cấm được, không bao giờ hứa được |
| Còn vế phải $N$ khác? | Nhìn qua một cửa sổ, rồi dùng hạt giống | Có thể không có gia đình nào, có một hay có nhiều |
| Đáp số dài bao nhiêu? | Mỗi tầng chừng nửa chữ số | Đây chỉ là cách ước lượng |

::: {.verse}
**Lời ghi của bà công chứng viên**

| Hai bên cùng lệch, chẳng chê,
| Nhân hai độ lệch, rước về một nhà.
| Hạt đầu bé tí thôi mà,
| Bao nhiêu đáp số sinh ra từ đây.
|
| Bánh xe, ngọn tháp, bò bầy,
| Đọc hai lượt cả, dấu này đóng xong.
| Ruộng kia rộng đến mênh mông,
| Vầng dương còn kém, vẫn không ai cày.
|
| Trại chung, ai ở cũng hay,
| Đồng hồ đã vặn, mai này lại reo.
:::

## Cánh cửa tiếp theo

Gần trưa, có bác thợ mộc lên đồi. Đó là một người phụ nữ cao lớn, túi áo có cây thước gấp, mỗi bên tai gài một cây bút chì. Nhà kho cần một cánh cửa mới. "Làng tôi không có nửa cái nào hết," bác nói. "Cưa đôi một tấm ván thì được hai tấm ván."

Bác còn đang vướng một đơn hàng. Có người có hai mặt bàn vuông lát gạch, to nhỏ có thể khác nhau. Số gạch ấy phải lát vừa đủ ba cái sàn vuông bằng nhau, không thừa viên nào, cũng không thiếu viên nào. Viết bằng chữ thì đó là $x^2+y^2=3z^2$, với các số nguyên dương.

![Hình 3. Hai lần thử. Lần thì thiếu một viên, lần thì thừa một viên.](figs/04-vi.svg)

Alice lấy đậu ra xếp. Với $1$ và $1$ thì thiếu một hạt cho ba cái sàn một viên. Với $2$ và $3$ thì thừa một hạt cho ba cái sàn bốn viên. Cô bé thử đến bốn mươi, còn Oliver ghi danh sách. Nhiều lần chỉ vướng đúng một hạt. Không lần nào vừa.

Bác thợ mộc không vội. Với sáu mươi mốt thửa ruộng, đáp số đã nấp sau mười chữ số, ai dừng ở bốn mươi thì chẳng đời nào thấy được. Vậy danh sách ấy chưa chứng minh được gì. Nhưng biết đâu ở đó chẳng có gì đang nấp cả. Làm sao chứng minh một phương trình không có đáp số, khi có vô số con số để thử?

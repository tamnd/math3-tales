---
title: Con số 3 không bao giờ đến
form: 2
quote: "Tôi đang trên đường tới đây, kẹt xe một chút thôi."
by: "Con số 3, nhắn bà thợ lát nền lần thứ chín"
---

Oliver đã lập hẳn một thời khóa biểu: chín giờ đóng xong đinh, chín rưỡi ăn sáng. Mười một giờ, cái đinh vẫn nằm trong tay cậu, còn quả trứng của cậu thì Alice đang ăn.

Cái nền hôm nay hình lòng chảo, không có số hạng chéo nào: tại điểm $(x;\ y)$, độ cao là $x^2+y^2$. Khách muốn đóng đinh ở đúng chỗ cao $3$. Ông để lại cây thước gấp của mình, trên thước có vạch cho các số nguyên và các phân số, ngoài ra không có gì nữa. Bà thợ lát nền quỳ gối lần từ điểm này sang điểm khác, còn Oliver đọc máy đo dưới nền, lần nào cũng đặt cùng một mũi tên dưới cả hai chân.

| Điểm | Số chỉ |
|---|---:|
| (3/2; 4/5) | 2,89 |
| (7/5; 1) | 2,96 |
| (5/4; 6/5) | 3,0025 |
| (17/10; 1/3) | 3,0011... |
| (13/8; 3/5) | 3,000625 |

"Thấy chưa, mỗi lúc một khá hơn," Oliver nói. Khắp lòng chảo, các điểm có tọa độ phân số nằm sát nhau đến mức muốn gần bao nhiêu cũng được. "Vậy thế nào chẳng có một điểm cho số $3$. Chỉ cần kiên nhẫn thôi."

![Hình 1. Các điểm có cả hai tọa độ là bội của 1/5, và đường nối những chỗ cao 3. Nhiều điểm nằm sát đường ấy, không điểm nào nằm trên đường. Vòng tròn phóng to một điểm gấp mười lần.](figs/01-vi.svg)

## Một mũi tên dưới cả hai chân

Trước hết hãy đặt tên cho thứ Oliver đọc suốt buổi sáng. Lấy một máy đo đối xứng $B$ và đặt cùng một mũi tên $\mathbf v$ dưới cả hai chân. Số chỉ $Q(\mathbf v)=B(\mathbf v,\mathbf v)$ gọi là một **dạng toàn phương**. Viết ra bằng số, đó là một tổng mà số hạng nào cũng là một con số nhân với hai chữ, hai chữ ấy có thể trùng nhau: $x^2+y^2$, hay như cái nền $x^2+4xy+y^2$ ở chuyện trước. Kéo mũi tên dài gấp $a$ lần thì ở cả hai chân đều gấp $a$ lần, cho nên

$$Q(a\mathbf v)=a^2\,Q(\mathbf v).$$

Hai chân lúc nào cũng làm giống nhau thì có mất mát gì không? Tưởng là có chứ, vì $B$ nhận mọi cặp mũi tên, còn $Q$ chỉ nhận những cặp sinh đôi. Thế mà chỉ cần ba lần đọc là tìm được số chỉ của một cặp bất kỳ. Ta có $Q(\mathbf u+\mathbf v)=Q(\mathbf u)+2B(\mathbf u,\mathbf v)+Q(\mathbf v)$, do đó

$$B(\mathbf u,\mathbf v)=\tfrac12\bigl(Q(\mathbf u+\mathbf v)-Q(\mathbf u)-Q(\mathbf v)\bigr).$$

![Hình 2. Ba lần đọc trên cái nền x² + 4xy + y². Từ 1, 1 và 6 tính ra được số chỉ của cả cặp.](figs/02-vi.svg)

Trên cái nền ở chuyện trước, hai cây thước đo với chính mình được $1$ và $1$, tổng của chúng được $6$. Vậy hai cây đo với nhau được $\frac12(6-1-1)=2$, và đó là con số nằm ngoài đường chéo chính. Số hạng chéo là $4xy$. Số $4$ ấy chia đều cho hai chỗ trên tấm biển, mỗi chỗ một nửa. Với $x^2+6xy+5y^2$, tấm biển là $\begin{pmatrix}1&3\\3&5\end{pmatrix}$. Còn trên chiếc đồng hồ có hai giờ thì chẳng ai chia đôi được, nên ở đó $xy$ không có tấm biển đối xứng nào cả.

## Giáo sư đếm phần thừa

Đến trưa, giáo sư Abel ghé qua. Ông xem bản danh sách những lần suýt trúng rồi hỏi mượn cái hộp đựng gạch thừa.

Ông xếp một hình vuông $4\cdot4$ viên, rồi dỡ ra xếp lại thành từng hàng ba viên. Thừa một viên. Với $5\cdot5$ viên, lại thừa một. Với $3\cdot3$ hay $6\cdot6$ viên thì không thừa viên nào. Bắt buộc phải thế thôi: số nguyên nào cũng có dạng $3k$, $3k+1$ hoặc $3k+2$, mà bình phương của hai loại sau là $9k^2+6k+1$ và $9k^2+12k+4$. Chia một số chính phương cho $3$ thì dư $0$ hoặc $1$, không bao giờ dư $2$.

![Hình 3. Những hình vuông bằng gạch, xếp lại thành hàng ba. Không thừa viên nào, hoặc thừa một viên.](figs/03-vi.svg)

Bây giờ cứ cho là ở đâu đó có một điểm với tọa độ phân số và độ cao $3$. Viết hai phân số với cùng một mẫu, $x=\frac ac$ và $y=\frac bc$, rồi rút gọn đến khi $a$, $b$, $c$ không còn ước chung nào ngoài $1$. Khi ấy

$$a^2+b^2=3c^2.$$

Vế phải chia cho $3$ thì dư $0$. Ở vế trái, mỗi bình phương dư $0$ hoặc $1$, nên cả hai cộng lại dư $0$, $1$ hoặc $2$. Tổng chỉ dư $0$ khi cả hai cùng dư $0$, tức là $a$ và $b$ đều chia hết cho $3$. Nhưng thế thì $a^2+b^2$ chia hết cho $9$, nên $3c^2$ chia hết cho $9$, nên $c^2$ chia hết cho $3$, và $c$ cũng vậy. Cả ba số đều chia hết cho $3$! Mà ước chung thì ta đã rút gọn hết rồi. Vậy không có điểm nào như thế. Ai quên rút gọn thì cứ việc chia cả ba số cho $3$, rồi chia nữa, chia không bao giờ hết. Ngoài số $0$ ra, chẳng số nguyên nào chịu nổi như vậy.

Oliver nhìn lại bản danh sách. Cậu có thể viết tiếp nhiều năm, dòng sau gần hơn dòng trước một chút, mà không bao giờ tới nơi.

::: {.verse}
**Con số 3 vắng nhà**

| Trăm phân số đã thử,
| Gần sát nút số ba.
| Thử thêm trăm lần nữa,
| Số ba vẫn vắng nhà.
|
| Gạch vuông xếp hàng ba,
| Dư một, hoặc dư không.
| Tổng chia ba vừa khít,
| Cạnh nào chia cũng xong.
|
| Chia rồi, chia tiếp được,
| Nhưng chia đến khi nào?
| Số nguyên đâu chia mãi,
| Số ba biết làm sao!
:::

Nếu khách mang đến một cây thước tốt hơn thì sao? Dùng số thực thì chỉ một phút là đóng xong đinh, ở điểm $(1;\ \sqrt2)$. Tấm biển và cái nền vẫn như cũ, chỉ có kho số ta được phép dùng là rộng thêm.

## Vẫn tấm biển ấy trên hai chiếc đồng hồ

Dạng nào cũng gắn với một trường, nên Alice mang tấm biển $\begin{pmatrix}1&0\\0&1\end{pmatrix}$ sang thử trên các đồng hồ. Đồng hồ có năm giờ chỉ có $25$ điểm, viết hết mọi độ cao ra cũng được. Đồng hồ có bảy giờ thì có $49$ điểm.

![Hình 4. Mọi độ cao x² + y² trên đồng hồ có năm giờ và trên đồng hồ có bảy giờ. Những chỗ cao 0 được khoanh tròn.](figs/04-vi.svg)

Ở chiếc thứ nhất thì tìm ra chỗ đóng đinh ngay: điểm $(2;\ 2)$ cao $4+4=8$, mà $8$ ở đây là $3$. Nhưng hãy nhìn điểm $(1;\ 2)$. Độ cao ở đó là $1+4=5$, tức là $0$. Một mũi tên khác vector 0 mà đo với chính nó lại được $0$, trong khi ta chỉ toàn cộng các bình phương! Có tám điểm như vậy. Đồng hồ có bảy giờ cũng có số $3$, ở điểm $(3;\ 1)$, nhưng số $0$ thì chỉ có ở góc $(0;\ 0)$. Muốn có thêm số $0$ thì phải có một bình phương là số đối của một bình phương khác. Trên đồng hồ năm giờ, số đối của $1$ là $4$, tức là $2^2$. Trên đồng hồ bảy giờ, số đối của $1$ là $6$, mà các bình phương ở đó chỉ có $0$, $1$, $2$ và $4$.

| Các số được dùng | Có chỗ nào cao 3 không? | Ngoài (0; 0) có chỗ nào cao 0 không? |
|---|---|---|
| Phân số | không bao giờ | không bao giờ |
| Số thực | (1; √2) | không bao giờ |
| Đồng hồ 5 giờ | (2; 2) | (1; 2) |
| Đồng hồ 7 giờ | (3; 1) | không bao giờ |

Thật ra, trên đồng hồ có số giờ nguyên tố thì số nào cũng xuất hiện. Lại lấy đồng hồ bảy giờ với bốn bình phương của nó. Muốn cao $3$ thì $x^2$ phải bằng $3-y^2$, mà $3-y^2$ cũng nhận bốn giá trị: $3$, $2$, $1$ và $6$. Bốn với bốn là tám, trong khi đồng hồ chỉ có bảy số. Vậy hai danh sách phải có số chung, và chỗ cần tìm ở đó. Với độ cao khác, cách đếm vẫn như vậy, và với số nguyên tố lẻ $p$ khác cũng thế. Ở đó $x$ và $-x$ có cùng bình phương, nên có $\frac{p+1}2$ bình phương, và hai danh sách dài chừng ấy cộng lại thì dài hơn $p$. Còn với hai giờ, độ cao $0$ và $1$ có ngay ở $(0;\ 0)$ và $(1;\ 0)$.

## Hai máy, hay vẫn chỉ là một?

Trong kho còn máy đo thứ hai, đọc ra $x^2+3y^2$. Đó là một máy khác hẳn, hay vẫn là máy thứ nhất ghi theo đôi thước khác? Nếu đổi thước mà biến được dạng toàn phương này thành dạng kia thì hai dạng gọi là **tương đương**. Nói bằng tấm biển, đó chính là $P^{\mathsf T}AP$ ở chuyện đầu.

Với số thực thì đúng là một. Rút ngắn cây thước thứ hai thành $\bigl(0;\ \frac1{\sqrt3}\bigr)$ thì nó chỉ $1$, và tấm biển trở thành $\begin{pmatrix}1&0\\0&1\end{pmatrix}$.

Với phân số thì không được làm thế, nhưng biết đâu có đôi thước nào khéo hơn? Đến đây cái đinh giúp ta. Hai dạng tương đương thì có cùng danh sách các số chỉ, vì chúng là một máy đo, chỉ có các mũi tên được ghi bằng những con số khác. Máy $x^2+3y^2$ chỉ $3$ ở $(0;\ 1)$. Máy $x^2+y^2$ thì không bao giờ. Vậy không đôi thước phân số nào biến được cái này thành cái kia, và chẳng ai phải mất công đi thử.

Nhưng cũng đừng vội kết luận. Dạng $2x^2+2y^2$ chỉ $2$ ở cả hai cây thước, trông cũng khác hẳn máy thứ nhất. Vậy mà

$$2x^2+2y^2=(x+y)^2+(x-y)^2.$$

Hai cây thước $\bigl(\frac12;\ \frac12\bigr)$ và $\bigl(\frac12;\ -\frac12\bigr)$ đo với chính mình ở đây đều được $1$, đo với nhau được $0$. Vẫn là máy thứ nhất, mà chỉ cần phân số.

![Hình 5. Những điểm mà x² + y² bằng 3 và những điểm mà x² + 3y² bằng 3. Đường thứ hai đi qua một điểm có tọa độ nguyên, đường thứ nhất không đi qua điểm nào có tọa độ phân số.](figs/05-vi.svg)

Vậy có bao nhiêu loại dạng là tùy trường. Đổi thước thì định thức được nhân với một bình phương, $(\det P)^2$. Hãy lấy các máy $x^2+dy^2$ trên các phân số, với $d$ là số nguyên tố: $2;\ 3;\ 5;\ 7;\ \dots$ Định thức của chúng là $d$, mà thương của hai số nguyên tố khác nhau không bao giờ là bình phương của một phân số. Vậy có vô hạn loại.

Trên đồng hồ có số giờ là số nguyên tố lẻ, những tấm biển hai hàng không suy biến chỉ chia làm hai loại: định thức là một bình phương ở đó, hoặc không phải. Điều này ta không chứng minh ở đây. Còn với số thực thì các dấu quyết định, và chuyện ấy phải kể riêng.

Có một chỗ dùng đến điều này mà ít ai ngờ tới. Người ta có thể ký tên vào một bức thư điện tử bằng những dạng toàn phương trên một trường nhỏ. Chủ nhân chữ ký giữ những dạng dễ giải, rồi đưa cho cả thế giới xem vẫn những dạng ấy ghi theo đôi thước khác. Ai không biết đôi thước thì chỉ thấy toàn số hạng chéo.

## Con đường đã đi

![Hình 6. Từ cái đinh ở độ cao 3 đến những dạng gắn liền với một trường.](figs/06-vi.svg)

Khách đi mua cây thước gấp mới. Thước này có thêm đúng một vạch, ở $\sqrt2$, và ông hãnh diện lắm. Oliver ăn sáng lúc hai giờ chiều.

Sáng hôm sau, cái nền $x^2+4xy+y^2$ ở sảnh bên kín đặc vết phấn. Đêm qua người thợ ca đêm đã đến, người mà chưa ai gặp mặt bao giờ. "Tôi vừa dọn lại một lượt," mẩu giấy để lại viết. "Số của tôi là $\frac32$ và $-\frac12$." Sổ của bà thợ thì ghi $1$ và $-3$, mà bà đã thử lại kỹ rồi. Có thể nào cả hai cùng đúng? Nếu vậy thì hai người giống nhau ở điểm gì?

## Bí mật toán học

> **Dạng toàn phương:** nếu $B$ là dạng song tuyến tính đối xứng trên $V$, trên một trường mà $1+1\neq0$, thì $Q(\mathbf v)=B(\mathbf v,\mathbf v)$ là dạng toàn phương của $B$. Ta có $Q(a\mathbf v)=a^2Q(\mathbf v)$.
>
> **Đường trở về:** $B(\mathbf u,\mathbf v)=\tfrac12\bigl(Q(\mathbf u+\mathbf v)-Q(\mathbf u)-Q(\mathbf v)\bigr)$. Vậy trong một cơ sở cho trước, mỗi dạng toàn phương ứng với đúng một ma trận đối xứng. Hệ số của mỗi số hạng chéo được chia đôi vào hai chỗ của ma trận ấy.
>
> **Các dạng tương đương:** hai dạng toàn phương có ma trận đối xứng $A$ và $A'$ là tương đương trên $F$ nếu $A'=P^{\mathsf T}AP$ với một ma trận khả nghịch $P$ có các phần tử thuộc $F$. Hai dạng tương đương nhận cùng những giá trị.
>
> **Các giá trị:** $x^2+y^2=3$ không có nghiệm $x,y\in\mathbb Q$. Trên mỗi trường có số phần tử là số nguyên tố, $x^2+y^2$ nhận mọi giá trị.

"Cùng những giá trị" là phép thử tốt để thấy hai dạng khác nhau. Còn khi hai danh sách khớp nhau thì chừng ấy chưa đủ để nói hai dạng tương đương. Còn phép chứng minh về số $3$ thì trả lời được một câu hỏi mà danh sách những lần suýt trúng, dài đến đâu, cũng không trả lời được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $Q(\mathbf v)=B(\mathbf v,\mathbf v)$ | Một mũi tên dưới cả hai chân | Độ cao, chiều dài, năng lượng |
| Đường trở về $B$ | Đọc ba lần: mũi này, mũi kia, tổng của chúng | Từ những cặp sinh đôi tìm ra mọi cặp |
| Một nửa hệ số chéo | $4xy$ chia cho hai chỗ | Viết tấm biển cho khỏi sai |
| Số dư | Gạch xếp hàng ba | Chứng minh rằng có thứ không bao giờ xuất hiện |
| Tương đương | Một máy đo, đôi thước khác | Biết cái gì mới thật, cái gì chỉ là viết khác đi |

## Thử nghĩ xem

1. Tấm biển của $3x^2-8xy+y^2$ là gì? Hãy thử lại bằng cách tính số chỉ của $(1;\ 0)$ với $(1;\ 1)$ theo hai cách.
2. Độ cao $2$ thì dễ, có ngay ở $(1;\ 1)$. Hãy tìm một điểm khác, có tọa độ là phân số mà không phải số nguyên.
3. Đem bình phương của các số nguyên chia cho $4$. Từ đó suy ra những số nào không bao giờ là tổng của hai bình phương số nguyên?

::: {.answers}
**Lời giải.** 1. Tấm biển là $\begin{pmatrix}3&-4\\-4&1\end{pmatrix}$. Với cặp đã cho, nó chỉ $3-4=-1$. Đọc ba lần: $Q(2;\ 1)=12-16+1=-3$, $Q(1;\ 0)=3$, $Q(1;\ 1)=-4$, nên $\frac12(-3-3+4)=-1$. 2. Chẳng hạn $\bigl(\frac75;\ \frac15\bigr)$, vì $\frac{49}{25}+\frac1{25}=2$. 3. Một bình phương chia cho $4$ dư $0$ hoặc $1$, nên hai bình phương cộng lại dư $0$, $1$ hoặc $2$. Các số chia cho $4$ dư $3$, tức là $3;\ 7;\ 11;\ 15;\ \dots$, không bao giờ xuất hiện.
:::

## Ghi chú lịch sử

**Một giải thưởng chia đôi.** Năm 1881, Viện Hàn lâm ở Paris ra đề: một số nguyên viết thành tổng của năm bình phương được bao nhiêu cách? Hermann Minkowski, sinh viên từ Königsberg, gửi đến cả một lý thuyết về dạng toàn phương. Viện Hàn lâm không biết rằng từ năm 1867 Henry Smith đã in phần phác thảo của một lời chứng minh, và bây giờ Smith viết lại cho đầy đủ. Ngày 2 tháng 4 năm 1883, Viện Hàn lâm trao giải cho cả hai. Smith không kịp biết tin: ông đã mất ngày 9 tháng 2. Minkowski khi ấy mười tám tuổi. Trong luận án tiến sĩ, ông vẫn viết về các dạng. Câu hỏi của ông cũng là câu hỏi của ta trước hai chiếc máy đo trong kho: có tất cả bao nhiêu loại?

*Nguồn: J. J. O'Connor và E. F. Robertson, "Hermann Minkowski" và "Henry John Stephen Smith", MacTutor.*

**Hỏi từng số nguyên tố.** Tháng 10 năm 1920, Helmut Hasse, khi ấy là sinh viên ở Marburg, tìm ra một nguyên lý cho các dạng toàn phương với phân số. Có mũi tên nào khác vector 0 mà dạng cho số $0$ không? Có, khi và chỉ khi điều ấy xảy ra với số thực, và xảy ra cả trong một loại hệ thống số riêng cho từng số nguyên tố $p$ mà thầy ông là Hensel đã nghĩ ra. Muốn biết hai dạng có tương đương không, người ta cũng hỏi như thế. Những hàng ba viên gạch của giáo sư là một mẩu nhỏ của nguyên lý này: chỉ xét số nguyên tố $3$ cũng đã đủ để loại cái đinh.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Helmut Hasse", MacTutor.*

---
title: Dọn các số hạng chéo
form: 2
quote: "Còn mỗi cái góc nhà nữa thôi. Sang tuần tôi ghé qua làm nốt."
by: "Một người thợ lát nền, một năm trước ngày ngôi nhà được bán"
---

"Nền lồi thì bà lát được," bà thợ lát nền nói. "Nền lõm bà cũng lát được. Nhưng còn *cái này* là cái gì?" Bà giơ tờ đơn đặt hàng ra xa cho dễ đọc, ngón cái chặn ngay lên một con số ở giữa.

Người ta sắp đặt một cỗ máy có cái chân cong, thành ra nền bên dưới cũng phải cong theo. Tại điểm $(x;\ y)$, độ cao của nền tính bằng xăng-ti-mét phải là

$$x^2+4xy+y^2.$$

Những cái nền như vậy bà ghép từ các tấm tôn. Ở cuối sân có ông thợ uốn tôn, mà cái máy của ông cũ lắm rồi. Mỗi tấm chỉ uốn được theo một hướng, như viên ngói máng, và đặt cây bút chì dọc lòng máng thì bút vẫn nằm im. Đằng này cái nền trong đơn lại cong lên dọc theo đường này và cong xuống dọc theo đường kia.

![Hình 1. Cái nền trong đơn đặt hàng. Hai dấu nằm ở (1; 1), chỗ nền cao, và ở (1; -1), chỗ nền thấp.](figs/01-vi.svg)

Oliver có ngay câu trả lời. Một tấm cho $x^2$, một tấm cho $y^2$, chồng lên nhau là độ cao tự cộng lại. Còn $4xy$ thì sao? "Có mỗi mẩu ở giữa ấy mà," cậu nói. "Ai nhìn vào đấy làm gì."

Alice thì nhìn. Một tay cô cầm tờ đơn, tay kia cầm cây thước gấp.

| Điểm | Nền của Oliver | Đơn đặt hàng |
|---|---:|---:|
| (1; 0) | 1 | 1 |
| (0; 1) | 1 | 1 |
| (1; 1) | 2 | 6 |
| (1; -1) | 2 | -2 |

Dọc theo hai cây thước thì Oliver đúng đến từng li, còn ra khỏi đó thì chỗ nào cũng sai. Một **số hạng chéo** như $4xy$ cứ ngủ yên khi ta đi dọc theo một cây thước. Hễ cả hai số cùng khác $0$ là nó thức dậy.

## Bình phương mang nợ

Vậy ông thợ uốn làm được gì? Một tấm tôn có một lòng máng thì độ cao có thể là $x^2$, là $y^2$, nhưng cũng có thể là $(x+2y)^2$. Tấm sau cùng này phẳng dọc theo đường $x+2y=0$, và cây bút chì nằm ở đấy. Nói gọn lại, mỗi tấm là một con số nhân với bình phương của một kim đo. Alice mở ngoặc ra:

$$(x+2y)^2=x^2+4xy+4y^2.$$

Mẩu ở giữa đây rồi! Có điều nó kéo theo hơi nhiều $y^2$: bốn mảnh, trong khi đơn chỉ đặt một. Ba mảnh thừa phải đem trả:

$$x^2+4xy+y^2=(x+2y)^2-3y^2.$$

![Hình 2. Hình vuông có cạnh x + 2y. Đơn đặt hàng chỉ có những mảnh tô màu. Ba mảnh y² là đi vay, phải trả lại.](figs/02-vi.svg)

Cách làm này gọi là **ghép thành bình phương**, sách ở ta hay gọi là phương pháp Lagrange. Ta gom mọi số hạng có $x$, coi chúng là phần đầu của một bình phương, rồi xem còn lại những gì. Phần còn lại không có $x$ nữa.

Ở $(1;\ 1)$, hai tấm cho $9-3=6$. Ở $(1;\ -1)$, chúng cho $1-3=-2$. Hai tấm là đủ, một tấm uốn lên và một tấm uốn xuống.

![Hình 3. Một tấm uốn lên và một tấm uốn xuống. Cộng độ cao của chúng lại thì được cái nền.](figs/03-vi.svg)

## Vậy phải dùng đôi thước nào?

Cái máy đo ở chuyện trước đọc được độ cao này. Tấm biển của nó ghi $\begin{pmatrix}1&2\\2&1\end{pmatrix}$, và nếu đặt cùng một mũi tên dưới cả hai chân thì nó chỉ $x^2+4xy+y^2$. Số $2$ có mặt hai lần, gộp lại thành số $4$. Mà tấm biển thì thay đổi theo thước. Đôi thước nào dọn được số $2$ ấy đi?

Mỗi tấm tôn có một kim đo riêng, là $x+2y$ hoặc $y$. Mỗi cây thước mới phải chỉ $1$ trên kim của mình và chỉ $0$ trên kim kia. Cây thứ nhất có $x+2y=1$ và $y=0$, vậy $\mathbf r_1=(1;\ 0)$. Cây thứ hai có $x+2y=0$ và $y=1$, vậy $\mathbf r_2=(-2;\ 1)$, và nó nằm dọc lòng máng của tấm thứ nhất. Alice lại đặt chúng xuống dưới chân, từng cặp một. Cây $\mathbf r_1$ là người quen cũ, đo với chính nó vẫn được $1$. Rồi đến

$$B(\mathbf r_1,\mathbf r_2)=1\cdot(-2)+2\cdot1=0,\qquad B(\mathbf r_2,\mathbf r_2)=4-8+1=-3.$$

Tấm biển mới là $\begin{pmatrix}1&0\\0&-3\end{pmatrix}$. Ngoài đường chéo chính không còn gì, còn trên đường chéo chính là hai con số của hai tấm tôn.

Hai vector có $B(\mathbf u,\mathbf v)=0$ gọi là **trực giao đối với dạng** $B$. Một cơ sở mà hai vector nào cũng như thế gọi là **cơ sở trực giao** của dạng ấy. Oliver áp ê-ke vào bản vẽ và phản đối ngay: góc giữa $(1;\ 0)$ và $(-2;\ 1)$ những khoảng $153$ độ! Nhưng ai bảo ở đây ê-ke được làm trọng tài? Ê-ke thuộc về một máy đo thôi, đó là tích vô hướng. Máy đo khác thì có những cặp khác cho số $0$.

![Hình 4. Hai cây thước (1; 0) và (-2; 1) nhìn không vuông góc chút nào. Đối với máy đo này thì chúng trực giao, vì kim chỉ số 0.](figs/04-vi.svg)

## Khi chẳng có gì để bắt đầu

Dòng tiếp theo trong đơn chỉ ghi $4xy$, thế là hết. Không $x^2$, không $y^2$, lấy đâu ra bình phương mà ghép. Bà thợ ngồi phịch xuống cái xô úp ngược.

Alice thì cho ngón tay đi dạo trên giấy. Đi dọc theo cây thước nào độ cao cũng bằng $0$. Nhưng đi theo đường chéo, nơi $y=x$, thì độ cao là $4x^2$, và thế là có một bình phương. Từng cây thước không có bình phương, nhưng tổng của hai cây lại có thể có. Cô bèn lấy hai đường chéo $(1;\ 1)$ và $(1;\ -1)$. Đo với chính mình, chúng được $4$ và $-4$. Đo với nhau thì được $0$.

Nhưng trong đơn gửi ông thợ uốn lại là những con số khác. Đo bằng đôi thước mới, mũi tên $(x;\ y)$ có hai số là $\frac{x+y}2$ và $\frac{x-y}2$. Một nửa đem bình phương thành một phần tư, và số $4$ vừa đủ để bù:

$$4xy=4\Bigl(\frac{x+y}2\Bigr)^2-4\Bigl(\frac{x-y}2\Bigr)^2=(x+y)^2-(x-y)^2.$$

## Có khi nào bị kẹt không?

Càng nhiều thước thì càng nhiều số hạng chéo, và người ta dễ lo rằng dọn được số này thì số khác lại hiện ra. Vậy hãy kể lại cách làm, lần này không nhắc đến bình phương. Ta có một dạng đối xứng $B$ trên một không gian hữu hạn chiều.

Trước hết cần một mũi tên $\mathbf v$ mà đo với chính nó không ra $0$. Có phải lúc nào cũng tìm được không? Hai mũi tên và tổng của chúng ràng buộc với nhau:

$$B(\mathbf u+\mathbf v,\mathbf u+\mathbf v)=B(\mathbf u,\mathbf u)+2B(\mathbf u,\mathbf v)+B(\mathbf v,\mathbf v).$$

Nếu mũi tên nào đo với chính nó cũng được $0$ thì $2B(\mathbf u,\mathbf v)=0$ với mọi cặp. Khi ấy tấm biển đã toàn số $0$, và ta được về nhà sớm. Chuyến đi dạo theo đường chéo khi nãy chính là như vậy.

Tiếp theo, mỗi mũi tên $\mathbf w$ còn lại được sửa cho trực giao với $\mathbf v$. Như ở Chương 8, ta bớt đi một lượng $\mathbf v$ vừa đủ để số chỉ với $\mathbf v$ thành $0$:

$$\mathbf w'=\mathbf w-\frac{B(\mathbf v,\mathbf w)}{B(\mathbf v,\mathbf v)}\,\mathbf v.$$

Ở cái nền của ta, $\mathbf v=(1;\ 0)$ và $\mathbf w=(0;\ 1)$ đo với nhau được $2$, còn $\mathbf v$ đo với chính nó được $1$. Vậy $\mathbf w'=(0;\ 1)-2(1;\ 0)=(-2;\ 1)$, đúng cây thước lúc trước. Các mũi tên trực giao với $\mathbf v$ thỏa mãn một phương trình, nên chúng làm thành một không gian con bớt đi một chiều. Ta làm gì trong đó thì các số $0$ của $\mathbf v$ vẫn còn nguyên. Cứ mang máy đo vào đó làm tiếp, sau nhiều nhất $n$ lượt là hết việc.

Ở một chỗ ta đã chia cho $2$. Trên chiếc đồng hồ có hai giờ, nơi $1+1=0$, không được phép chia như vậy. Ở đó, với dạng $u_1v_2+u_2v_1$, mũi tên nào đo với chính nó cũng được $0$, vậy mà $(1;\ 0)$ và $(0;\ 1)$ đo với nhau lại được $1$. Không đôi thước nào dọn được. Dạng không đối xứng thì cũng đành chịu: tấm biển toàn số $0$ ngoài đường chéo chính là tấm biển đối xứng, mà ta đã thấy tính đối xứng không phụ thuộc vào thước.

## Vẫn việc ấy, làm bằng bút chì

Làm ngay trên tấm biển thì chẳng cần đến chữ nào. Lấy các hàng khác trừ đi bội của hàng thứ nhất để cột của nó trống ra, rồi làm y như thế với các cột. Đó chính là $P^{\mathsf T}AP$ làm từng bước, vì ma trận nhân bên phải thì đổi các cột, nhân bên trái thì đổi các hàng. Với ba biến, ta lấy

$$x^2+4y^2+6z^2+4xy+6xz+10yz.$$

![Hình 5. Một tấm biển ba hàng. Hàng 2 và hàng 3 trừ đi hai lần và ba lần hàng 1, các cột cũng thế. Sau đó dùng hàng 3 để dọn hàng 2: hàng 2 trừ đi một phần ba hàng 3, cột 2 cũng thế.](figs/05-vi.svg)

Bình phương thứ nhất là $(x+2y+3z)^2$. Trong nó có $4y^2$, $9z^2$ và $12yz$, mà đơn đặt $4y^2$, $6z^2$ và $10yz$. Vậy còn lại $-3z^2-2yz$, không có $y^2$ nào. Nhưng $z^2$ thì có, nên ta bắt đầu từ $z$:

$$-3z^2-2yz=-3\bigl(z+\tfrac13y\bigr)^2+\tfrac13y^2.$$

Cộng cả lại, cái nền là

$$(x+2y+3z)^2-3\bigl(z+\tfrac13y\bigr)^2+\tfrac13y^2.$$

Người đo đất hay người tính cầu có những tấm biển đối xứng khổng lồ, hàng nghìn hàng. Họ cũng dọn theo lối này, chỉ kỹ hơn trong việc chọn thứ tự các hàng. Vì hai bên đường chéo chính lúc nào cũng khớp nhau, chỉ cần ghi một nửa tấm biển và làm khoảng một nửa công việc.

::: {.verse}
**Mẩu ở giữa**

| Nằm ngang giữa cửa giữa nhà,
| Phẳng thì chẳng phẳng, cong mà hai bên.
| Ghép vuông thì chớ có quên:
| Phần thừa đi mượn phải đền về sau.
| Bình phương chẳng có thì sao?
| Cứ đi đường chéo, thế nào cũng xong.
| Giữa hai cây thước là không,
| Hai tờ tôn uốn nằm chồng lên nhau.
:::

| Khó ở đâu | Ví dụ | Làm thế nào |
|---|---|---|
| Có sẵn bình phương | $x^2+4xy+y^2$ | Ghép cho trọn |
| Không có bình phương, chỉ có số hạng chéo | $4xy$ | Bắt đầu bằng $x+y$ và $x-y$ |
| Không đối xứng | $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | Không đôi thước nào dọn được |
| $1+1=0$ | $u_1v_2+u_2v_1$ | Không đôi thước nào dọn được |

## Con đường đã đi

![Hình 6. Từ cái nền có số hạng chéo đến đôi thước không còn số hạng chéo.](figs/06-vi.svg)

Đến chiều thì nền lát xong, lòng máng nào cũng có một cây bút chì nằm im. Để chứng minh rằng chẳng ai để ý mẩu ở giữa, Oliver bưng một tách trà đầy đi ngang qua. Bà thợ cầm giẻ lau theo sau.

Người khách kế tiếp chỉ nhờ đóng một cái đinh. Nền nhà ông ta có độ cao $x^2+y^2$ tại điểm $(x;\ y)$, chẳng có số hạng chéo nào, và cái đinh phải nằm đúng chỗ cao $3$. Ngặt một nỗi, cây thước gấp của ông chỉ có số nguyên và phân số. Bà thợ phải đánh dấu ở điểm nào đây?

## Bí mật toán học

> **Cơ sở trực giao của một dạng:** cho $B$ là dạng song tuyến tính đối xứng trên không gian $V$ có số chiều hữu hạn $n$, trên một trường mà $1+1\neq0$. Khi đó $V$ có cơ sở $\mathbf r_1,\dots,\mathbf r_n$ với $B(\mathbf r_i,\mathbf r_j)=0$ khi $i\neq j$.
>
> **Viết bằng ma trận:** với mỗi ma trận đối xứng $A$ trên một trường như thế, có ma trận khả nghịch $P$ sao cho $P^{\mathsf T}AP$ là ma trận đường chéo.
>
> **Viết bằng bình phương:** $B(\mathbf v,\mathbf v)=d_1y_1^2+\dots+d_ny_n^2$, trong đó $d_i=B(\mathbf r_i,\mathbf r_i)$ và $y_i$ là tọa độ của $\mathbf v$ trong cơ sở ấy. Sách ở ta gọi cách viết này là **dạng chính tắc**.

Định lý chỉ nói "có một cơ sở", chứ không nói cơ sở ấy là duy nhất. Ngay từ mũi tên đầu tiên bạn đã được chọn, và chọn khác đi thì các số $d_i$ có thể khác. Định lý cũng không nói gì về trị riêng. Ở đây chỉ cần phân số, còn trị riêng của một tấm biển toàn số nguyên thì nhiều khi phải có căn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Số hạng chéo | Nằm yên trên hai cây thước, rời thước là thức dậy | Hiểu vì sao đọc trên hai cây thước là chưa đủ |
| Ghép thành bình phương | Hình vuông có mấy góc đi vay | Dọn hết số hạng chéo của một biến |
| $4xy$ | Đi dạo theo đường chéo | Tạo ra bình phương ở nơi không có |
| Trực giao đối với $B$ | Kim chỉ $0$, mặc cho ê-ke nói gì | Chọn thước hợp với máy đo đang dùng |
| Hàng và cột cùng lúc | Một cây chổi quét hai lượt | Dọn tấm biển mà không cần chữ |

## Thử nghĩ xem

1. Hãy dọn số hạng chéo của $x^2+6xy+5y^2$. Bạn đặt hai tấm tôn nào?
2. Với những số $c$ nào thì chỉ một tấm tôn là đủ cho $x^2+cxy+4y^2$? Khi ấy cây bút chì nằm theo hướng nào?
3. Oliver dọn $x^2+4xy+y^2$ nhưng bắt đầu từ $y$. Cậu được gì, và cây thước thứ hai của cậu là cây nào?

::: {.answers}
**Lời giải.** 1. $(x+3y)^2-4y^2$, một tấm uốn lên, một tấm uốn xuống. 2. Bình phương phải ghép là $(x+\tfrac c2y)^2$, và nó kéo theo $\tfrac{c^2}4y^2$. Vậy $\tfrac{c^2}4$ phải bằng $4$. Với $c=4$, tấm tôn là $(x+2y)^2$, bút chì nằm dọc theo $(-2;\ 1)$. Với $c=-4$, tấm tôn là $(x-2y)^2$, bút chì nằm dọc theo $(2;\ 1)$. 3. Cậu được $(y+2x)^2-3x^2$. Cây thước thứ nhất là $(0;\ 1)$, cây thứ hai là $(1;\ -2)$, và số chỉ vẫn là $1$ và $-3$.
:::

## Ghi chú lịch sử

**Bốn dải giấy.** Al-Khwarizmi làm việc ở Baghdad, tại Ngôi nhà Thông thái, và đề tặng ca-líp al-Mamun một cuốn sách về phép tính. Từ một chữ trong nhan đề sách, al-jabr, về sau người châu Âu có chữ "algebra", tức là đại số. Trong sách có bài toán: một bình phương cộng với mười lần căn của nó thì bằng 39. Ông vẽ hình vuông ấy rồi dán vào mỗi cạnh một dải rộng $2\tfrac12$. Hình mới có diện tích 39, nhưng thiếu bốn góc, mỗi góc $6\tfrac14$, cả thảy là 25. Bù vào thì hình vuông lớn có diện tích $64$, cạnh là $8$, và cạnh phải tìm là $8-5=3$. Đó chính là hình vuông mang nợ của ta, vẽ trước cái nền này hơn một nghìn năm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Abu Ja'far Muhammad ibn Musa Al-Khwarizmi", MacTutor.*

**Đồng đội in giúp.** André-Louis Cholesky là sĩ quan Pháp chuyên đo đạc đất đai, từng làm việc ở đảo Crete và ở Bắc Phi. Đo đạc sinh ra rất nhiều phương trình có tấm biển đối xứng, và ông tìm được một cách giải biết tận dụng sự đối xứng ấy. Ngày 31 tháng 8 năm 1918, mười tuần trước khi chiến tranh kết thúc, ông mất vì vết thương mà chưa kịp công bố phương pháp của mình. Năm 1924 một sĩ quan cùng đơn vị tên là Benoit làm việc đó thay ông, rồi suốt hai mươi năm cũng ít ai để ý. Ngày nay nhiều chương trình giải phương trình có một bước mang tên Cholesky. Đó là cách dọn hàng và cột của ta, dành cho những tấm biển mà bình phương nào cũng mang dấu cộng.

*Nguồn: J. J. O'Connor và E. F. Robertson, "André-Louis Cholesky", MacTutor.*

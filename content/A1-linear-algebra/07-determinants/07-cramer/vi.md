---
title: Phương pháp bí mật của ông Cramer
form: 2
quote: "Bí mật của tôi giữ được bao nhiêu năm, cho tới hôm có người ăn hết cái bánh mì."
by: "Mảnh giấy gói, còn dính bơ"
---

Mảnh giấy ấy từng dùng để gói bánh mì, và chỗ nào không dính bơ thì còn đọc được. Giấy ghi rằng hai viên đá đỏ và một viên đá xám xếp thành hàng dài bảy gang. Một viên đỏ và ba viên xám dài mười một gang. Gang ở đây là gang tay của bác đo đất, vì thước dây còn nằm dưới bãi cỏ nên bác chẳng có gì khác để đo. Các viên đỏ dài bằng nhau, các viên xám cũng dài bằng nhau, nhưng chưa ai nghĩ đến chuyện đo riêng một viên.

Gọi $x$ là chiều dài một viên đỏ, $y$ là chiều dài một viên xám, thì mảnh giấy nói rằng

$$\begin{aligned}2x+y&=7\\x+3y&=11\end{aligned}$$

Ở góc giấy có dòng chữ "Phương pháp bí mật, xem phụ lục". Giáo sư biết phụ lục ấy, nằm cuối một cuốn sách về các đường cong của ông Cramer, người Geneva, và trên giá sách của giáo sư có cuốn ấy. Làm sao biết một viên đá dài bao nhiêu khi ta chỉ thấy viên ấy xếp chung với những viên khác?

![Hình 1. Hai hàng đá trên mảnh giấy. Ta chỉ biết chiều dài của cả hàng.](figs/01-vi.svg)

## Ba mảnh đất

Oliver có thể giải bằng phép khử, và cậu nói ngay như vậy. Nhưng phụ lục làm cách khác: biến mảnh giấy thành những mảnh đất. Ta đọc các con số theo cột. Đá đỏ có hai viên ở hàng trên, một viên ở hàng dưới. Đá xám có một viên ở hàng trên, ba viên ở hàng dưới. Hai chiều dài ở vế phải cũng làm thành một cột.

$$\mathbf a_1=\begin{pmatrix}2\\1\end{pmatrix},\qquad \mathbf a_2=\begin{pmatrix}1\\3\end{pmatrix},\qquad \mathbf b=\begin{pmatrix}7\\11\end{pmatrix}$$

Bây giờ mảnh giấy nói $x\mathbf a_1+y\mathbf a_2=\mathbf b$. Ta vẽ được điều này. Chiều dài hàng thứ nhất tính sang phải, chiều dài hàng thứ hai tính lên trên, đều bằng gang. Ta đi $x$ bước kiểu $\mathbf a_1$, rồi $y$ bước kiểu $\mathbf a_2$, và đến đúng $\mathbf b$. Hai chiều dài chưa biết đã trở thành hai số bước chân.

![Hình 2. Ta muốn đến điểm (7, 11) bằng những bước đỏ và những bước xám. Mỗi loại mấy bước? Hình chỉ vẽ mỗi loại một bước.](figs/02-vi.svg)

Phụ lục đòi ba mảnh đất. Mảnh thứ nhất có hai cạnh là hai cột. Để có mảnh thứ hai, ta bỏ cột đỏ ra và đặt $\mathbf b$ vào chỗ ấy. Để có mảnh thứ ba, ta đặt $\mathbf b$ vào chỗ của cột xám.

| Mảnh đất | Hai cạnh | Con số |
|---|---|---:|
| Đúng như trên giấy | $\mathbf a_1$ và $\mathbf a_2$ | $2\times3-1\times1=5$ |
| $\mathbf b$ thay cho đỏ | $\mathbf b$ và $\mathbf a_2$ | $7\times3-1\times11=10$ |
| $\mathbf b$ thay cho xám | $\mathbf a_1$ và $\mathbf b$ | $2\times11-7\times1=15$ |

Sau đó chỉ việc chia, và hai viên đá hiện ra:

$$x=\frac{10}{5}=2,\qquad y=\frac{15}{5}=3$$

Đó là **quy tắc Cramer**. Thử lại với mảnh giấy thì khớp, vì $2\times2+3=7$ và $2+3\times3=11$.

![Hình 3. Ba mảnh đất có các con số 5, 10 và 15.](figs/03-vi.svg)

## Mảnh đất thì liên quan gì đến viên đá

Đáp số đúng mà không hiểu vì sao đúng, cô bé Alice không thích thế. Viên đá đâu phải là mảnh đất. Chiều dài viên đá đỏ vì sao có mặt trong mảnh đất thứ hai?

Mảnh đất thứ hai có hai cạnh $\mathbf b$ và $\mathbf a_2$. Trong $\mathbf b$ có $x$ bước đỏ và $y$ bước xám. Ở truyện 7.2 ta đã thấy: đẩy một cạnh dọc theo cạnh kia thì diện tích giữ nguyên. Vậy ta đẩy $\mathbf b$ lùi lại dọc theo $\mathbf a_2$ cho đến khi mọi bước xám trong đó biến mất. Ta không biết có bao nhiêu bước xám, nhưng không sao, vì đẩy xa bao nhiêu diện tích cũng không đổi. Phần còn lại của $\mathbf b$ là $x\mathbf a_1$.

Mảnh đất sau khi đẩy có hai cạnh $x\mathbf a_1$ và $\mathbf a_2$, tức là lớn gấp $x$ lần mảnh thứ nhất. Vậy con số của mảnh thứ hai là $5x$. Đo được $10$ thì $x$ phải bằng $2$.

![Hình 4. Đầu cạnh xanh trượt trên một đường ray song song với cạnh xám. Diện tích vẫn là 10, và cuối cùng trong đó nằm vừa hai mảnh thứ nhất.](figs/04-vi.svg)

Các điều luật ở truyện 7.2 nói lại điều ấy trong một dòng:

$$\det(x\mathbf a_1+y\mathbf a_2,\ \mathbf a_2)=x\det(\mathbf a_1,\mathbf a_2)+y\det(\mathbf a_2,\mathbf a_2)$$

Định thức cuối cùng có hai cột trùng nhau nên bằng $0$. Đá xám rời khỏi phép tính như vậy đó. Nếu có mười loại đá thì chín loại cũng sẽ rời đi như thế, chỉ còn lại đúng loại ta đang hỏi.

## Nhân chứng nói đi nói lại

Oliver bắt đầu mê cái phụ lục và lục tìm thêm những mảnh giấy khác. Cậu tìm được một mảnh ở đáy hộp. Giấy ghi rằng hai đỏ một xám dài bảy gang, còn bốn đỏ hai xám dài mười bốn gang. Lại có đủ hai hàng, cậu mừng lắm. Cả ba mảnh đất đều ra $0$. Cậu viết $x=\frac00$ rồi hỏi như thế là mấy gang.

::: {.verse}
**Nhân chứng**

| "Hai đỏ thêm một xám,
| Đúng bảy gang, xin thề!"
| "Còn gì hay hơn nữa
| Thì cứ kể tôi nghe."
|
| "Bốn đỏ thêm hai xám
| Là mười bốn, chẳng sai!"
| Quan tòa mèo ngáp nhẹ:
| "Thì vẫn thế, nhân hai.
|
| Đá dài hay đá ngắn
| Nào ai đoán được đâu.
| Hai lời mà một chuyện,
| Tòa nghỉ, hẹn hôm sau."
:::

Hàng thứ hai chính là hàng thứ nhất xếp hai lần, nên chẳng cho biết thêm điều gì. Viên đỏ có thể dài một gang và viên xám năm gang, hoặc hai và ba, hoặc ba và một, trường hợp nào mảnh giấy cũng bằng lòng. Còn nếu hàng thứ hai dài $15$ gang thì mảnh giấy tự cãi lại mình, và chẳng có cỡ đá nào hợp cả.

Trong cả hai trường hợp, hai cột $(2,4)$ và $(1,2)$ nằm trên cùng một đường thẳng, nên mảnh đất thứ nhất bẹp lại thành một vạch. Không được chia cho $0$, vì thế quy tắc đành chịu.

![Hình 5. Mỗi hàng đá cho một đường thẳng gồm những cặp chiều dài có thể có. Hai đường cắt nhau tại một điểm, hoặc trùng nhau, hoặc không gặp nhau.](figs/05-vi.svg)

| Mảnh giấy | Mảnh đất thứ nhất | Hai mảnh còn lại | Chiều dài phù hợp |
|---|---:|---:|---|
| 7 và 11 | 5 | 10 và 15 | đúng một cặp |
| 7 và 14, cùng một hàng kể hai lần | 0 | 0 và 0 | vô số |
| 7 và 15, tự mâu thuẫn | 0 | −1 và 2 | không có |

Có thể ta tưởng ba số $0$ thì lúc nào cũng có vô số đáp số. Với ba loại đá thì không phải. Nếu $x+y+z$ bằng $1$ ở hàng đầu, bằng $2$ ở hàng thứ hai và bằng $3$ ở hàng thứ ba, thì cả bốn định thức đều bằng $0$ mà vẫn chẳng có đáp số nào. Vậy nên đọc bảng như sau. Khi diện tích mảnh đất thứ nhất bằng $0$ mà có một mảnh khác thì không, chẳng cỡ đá nào hợp cả, vì $x\times0$ không bao giờ bằng $-1$. Khi tất cả đều bằng $0$, phải quay về phép khử. Phép khử cho biết ta gặp trường hợp nào trong hai trường hợp ấy.

## Một bảng số cho mọi mảnh giấy

Hôm sau bác đo đất đo lại hàng thứ nhất, và lần này được bảy gang rưỡi. Có phải làm lại từ đầu không? Ta cứ để hai chữ $b_1$ và $b_2$ ở chỗ hai chiều dài rồi tính một lần cho xong:

$$x=\frac{3b_1-b_2}{5},\qquad y=\frac{-b_1+2b_2}{5}$$

Hai công thức này trả lời mọi mảnh giấy có cùng số viên đá trong từng hàng. Với $7{,}5$ và $11$, ta được $x=2{,}3$ và $y=2{,}9$. Ta còn thấy một sai số gây ra chuyện gì. Hàng thứ nhất đo dư nửa gang thì viên đỏ dài thêm $0{,}3$ gang, viên xám ngắn bớt $0{,}1$ gang. Nếu số ở mẫu nhỏ hơn $5$ nhiều mà các số ở tử vẫn thế thì vẫn sai số ấy mà tai hại hơn nhiều.

Bốn số $3$, $-1$, $-1$, $2$ đem chia cho $5$ làm thành ma trận nghịch đảo, tức là đường về ở truyện 7.6. Chúng là các phần bù đại số ở truyện 7.5. Trong mảnh đất dùng để tìm $x$, cột $\mathbf b$ đứng ở chỗ của cột 1. Khai triển theo cột ấy thì mỗi số $b$ được nhân với phần bù đại số của chỗ ấy. Ma trận cỡ 2 mà gạch bỏ một hàng và một cột thì chỉ còn một con số, và con số ấy được coi là định thức cỡ 1. Vậy $b_1$ được nhân với $3$, còn $b_2$ được nhân với $-1$.

Các phần bù đại số của *cột* 1 đã thành *hàng* 1 của ma trận nghịch đảo. Vì thế phải chuyển vị cả bảng phần bù đại số, đổi hàng thành cột. Với hai loại đá của ta thì không nhìn ra điều này, vì bảng ấy chuyển vị rồi vẫn y như cũ. Nhưng hãy lấy hai hàng $(2,5)$ và $(1,3)$. Các phần bù đại số làm thành hai hàng $(3,-1)$ và $(-5,2)$, chuyển vị thì được hai hàng $(3,-5)$ và $(-1,2)$. Định thức bằng $1$, nên đó chính là ma trận nghịch đảo.

Với ba loại đá cũng làm như vậy. Giả sử một mảnh giấy mới ghi ba hàng đá dài $5$, $5$ và $2$ gang. Hàng đầu có một viên đỏ và hai viên xám, hàng giữa có một viên xám và ba viên trắng, hàng cuối có một viên đỏ và một viên trắng. Với chỗ ở hàng 1, cột 2, ta gạch bỏ hàng ấy và cột ấy. Định thức con là $0\times1-3\times1=-3$, chỗ ấy là ô đen, nên phần bù đại số là $3$. Ba phần bù đại số của hàng 1 là $1$, $3$ và $-1$, nên định thức là $1\times1+2\times3+0\times(-1)=7$. Cả chín phần bù đại số, chuyển vị rồi chia cho $7$, làm thành ma trận nghịch đảo:

$$A=\begin{pmatrix}1&2&0\\0&1&3\\1&0&1\end{pmatrix},\qquad A^{-1}=\frac17\begin{pmatrix}1&-2&6\\3&1&-3\\-1&2&1\end{pmatrix}$$

Hàng thứ nhất cho biết viên đỏ dài $(1\times5-2\times5+6\times2)/7=1$ gang. Cũng làm như thế thì viên xám dài $2$ gang và viên trắng dài $1$ gang.

![Hình 6. Ba loại đá. Bảng phần bù đại số được chuyển vị, nhân với ba số 5, 5, 2 trên mảnh giấy rồi chia cho 7. Ba viên đá dài 1, 2 và 1 gang.](figs/06-vi.svg)

Bảng phần bù đại số sau khi chuyển vị gọi là **ma trận phụ hợp**, viết là $\operatorname{adj}A$. Nếu $A$ toàn số nguyên thì bảng ấy cũng toàn số nguyên. Nếu thêm định thức bằng $1$ hoặc $-1$ thì ma trận nghịch đảo cũng toàn số nguyên. Thầy cô giáo vẫn tìm những ma trận như thế khi muốn ra một bài tập có đáp số tròn trĩnh.

## Một trăm loại đá

Oliver nảy ra một ý cuối cùng. Từ nay cậu sẽ dùng cách này để làm hết bài tập về nhà, và làm luôn bài tính của một xưởng đóng tàu mà cậu từng đọc, có một trăm ẩn số.

Với một trăm ẩn, quy tắc cần $101$ định thức: định thức đầu tiên, rồi mỗi ẩn thêm một định thức. Tính bằng phép khử thì mỗi định thức mất chừng $670\,000$ phép tính, tất cả là $67$ triệu. Nhưng nếu khử ngay trên hệ phương trình thì cả trăm ẩn cùng hiện ra, mà chỉ tốn hơn $670\,000$ phép tính một chút. Khi các con số đã bị làm tròn, quy tắc này còn có thể làm mất nhiều chữ số chính xác hơn so với phép khử làm cẩn thận, vì hai định thức của một phân số bị làm tròn riêng rẽ.

![Hình 7. Khối lượng tính toán cho 100 ẩn. Mỗi ô vuông nhỏ là một lần khử.](figs/07-vi.svg)

| Ta cần gì | Nên dùng gì |
|---|---|
| Hai hoặc ba ẩn | Quy tắc Cramer |
| Có chữ thay cho số | Quy tắc Cramer, vì một công thức dùng cho mọi trường hợp |
| Xem đáp số xê dịch thế nào khi một chiều dài xê dịch | Quy tắc Cramer |
| Nhiều ẩn, số nào cũng đã biết | Phép khử |

## Con đường đã đi

![Hình 8. Cách làm trong phụ lục.](figs/08-vi.svg)

Vậy là phương pháp ấy chưa bao giờ bí mật. Cuốn sách viết về đường cong, và ông Cramer không muốn đang giữa một đường cong lại dừng để giảng phương trình. Người ta làm phụ lục là vì thế. Bác đo đất xếp đá đỏ và đá xám quanh bãi cỏ. Alice chép lại trang sách, gọn hơn một chút, vào mặt sau mảnh giấy:

::: {.verse}
**Trích phụ lục**

| Cột làm cạnh, đất hiện ra,
| Đo xem con số đó là số chi.
| Số 0 thì gấp sách đi,
| Quay về phép khử, còn gì mà chia.
| Khác số 0, một cột lìa,
| Nhường cho vế phải chỗ kia mà ngồi.
| Đo thêm lần nữa, chia rồi,
| Một viên lộ mặt, xin mời viên sau.
| Hai ba viên, tính rất mau,
| Trăm viên, phụ lục lắc đầu xin tha.
:::

Lúc cất sách, giáo sư mở nhầm cánh tủ. Sau cánh cửa ấy là một thị trấn. Có nhà thờ, có tiệm bánh mì, có một cái ao tròn, và bên mép tấm ván đỡ có một cái núm vặn ghi các số từ 1 đến 3. Bác đo đất đã đo bao nhiêu mảnh ruộng có hai cạnh, nhưng bác chưa thấy cái ao nào có cạnh. Vặn cái núm ấy thì cái ao sẽ ra sao?

## Bí mật toán học

> **Quy tắc Cramer.** Cho $A$ là ma trận $n\times n$ với $\det A\ne0$, và $\mathbf b$ là vector có $n$ số. Khi đó $A\mathbf x=\mathbf b$ có đúng một nghiệm, và $x_i=\dfrac{\det A_i}{\det A}$ với $i=1,\dots,n$. Ở đây $A_i$ là ma trận $A$ sau khi thay cột $i$ bằng $\mathbf b$.
>
> **Ma trận nghịch đảo.** Số ở hàng $i$, cột $j$ của $\operatorname{adj}A$ là phần bù đại số $C_{ji}$. Với mọi ma trận $A$ cỡ $n\times n$, $A\operatorname{adj}A=(\det A)\,I$. Nếu $\det A\ne0$ thì $A^{-1}=\dfrac{1}{\det A}\operatorname{adj}A$.
>
> **Định thức bằng 0.** Nếu $\det A=0$ thì $A\mathbf x=\mathbf b$ vô nghiệm hoặc có vô số nghiệm.

Chữ $i$ nhỏ trong $x_i$ đánh số các ẩn, còn trong $A_i$ thì cho biết cột nào đã bị thay. Trong $C_{ji}$ hai chỉ số đứng theo thứ tự ngược lại, vì bảng đã được chuyển vị. Vì sao $A\operatorname{adj}A=(\det A)\,I$? Hàng 1 của $A$ nhân với cột 1 của bảng đã chuyển vị chính là khai triển theo hàng 1, nên được $\det A$. Hàng 1 nhân với cột 2 là khai triển của một ma trận có hàng 2 chép lại từ hàng 1, nên được $0$. Còn trong điều cuối cùng, không bao giờ có đúng hai nghiệm: hai điểm đã là nghiệm thì mọi điểm trên đường thẳng qua hai điểm ấy cũng là nghiệm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hai hàng là những bước chân | Bước đỏ và bước xám đi đến cùng một điểm | Nhìn hệ phương trình như một câu hỏi về mũi tên |
| Quy tắc Cramer | Một cạnh rời mảnh đất, $\mathbf b$ vào thay chỗ | Tìm một ẩn mà không cần các ẩn khác |
| Lý do | Cạnh xanh trượt trên đường ray | Hiểu vì sao các ẩn khác biến mất |
| Mảnh đất thứ nhất có diện tích 0 | Nhân chứng kể một hàng hai lần | Biết lúc nào phải quay về phép khử |
| Ma trận phụ hợp | Bảng phần bù đại số đã chuyển vị | Viết ma trận nghịch đảo bằng một công thức |
| Khối lượng tính | 101 ô vuông nhỏ bên cạnh một ô | Đừng dùng quy tắc cho hệ lớn |

## Thử nghĩ xem

1. Giải hệ $x+2y=4$ và $3x-y=5$ bằng quy tắc Cramer.
2. Một ma trận có hai hàng $(4,3)$ và $(1,1)$. Hãy tìm ma trận nghịch đảo. Vì sao trong đó không có phân số?
3. Một mảnh giấy ghi $x+2y=3$ và $2x+ty=6$, còn số $t$ bị vết bơ che mất. Quy tắc cho biết gì, và với $t$ nào thì quy tắc đành chịu?

::: {.answers}
**Lời giải.** 1. Mảnh thứ nhất là $1\times(-1)-2\times3=-7$. Hai mảnh kia là $4\times(-1)-2\times5=-14$ và $1\times5-4\times3=-7$. Vậy $x=2$ và $y=1$. 2. Định thức là $4\times1-3\times1=1$, và ma trận nghịch đảo có hai hàng $(1,-3)$ và $(-1,4)$. Các phần bù đại số đều là số nguyên, và ta chỉ chia cho $1$. 3. Mảnh thứ nhất là $t-4$, hai mảnh kia là $3t-12$ và $0$. Với $t\ne4$ ta được $x=3$ và $y=0$, dù $t$ là số nào. Với $t=4$ thì mảnh thứ nhất bằng $0$. Khi ấy hàng thứ hai chính là hàng thứ nhất kể hai lần, và có vô số đáp số.
:::

## Ghi chú lịch sử

**Hai giáo sư chung một ghế.** Năm 1724, ở Geneva có ba người cùng muốn một ghế giáo sư. Hai người trong số đó còn rất trẻ, là Gabriel Cramer và Giovanni Ludovico Calandrini. Những người cai quản thành phố trao cho hai người chung một ghế giáo sư toán, công việc chia đôi mà lương cũng chia đôi. Mỗi người được đi xa hai ba năm, trong lúc ấy người kia làm hết việc và lĩnh hết lương. Bạn bè gọi họ là Castor và Pollux, tên hai anh em sinh đôi trong thần thoại. Năm 1750, sách của Cramer về các đường cong ra đời. Trong đó ông tìm một đường cong đi qua năm điểm cho trước. Việc này dẫn đến năm phương trình với năm ẩn, và ông mời người đọc xem phụ lục, nơi có quy tắc của chúng ta.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Gabriel Cramer" và "Matrices and determinants", MacTutor.*

**Ông không phải người đầu tiên.** Colin Maclaurin đã chứng minh quy tắc này cho hai ẩn và ba ẩn trong cuốn "Treatise of Algebra". Ông viết sách trong những năm 1730, nhưng mãi đến năm 1748 sách mới được in, hai năm sau khi ông mất. Năm 1745, một đạo quân tiến về Edinburgh, và Maclaurin phải lo sửa tường thành. Ông kể rằng mình "làm việc ngày đêm". Người ta hứa cho ông hàng trăm thợ, nhưng ông khó lắm mới có được vài chục. Thành phố mở cổng đầu hàng, còn ông chạy sang nước Anh. Hai năm sau cuốn sách của Maclaurin, Cramer nêu quy tắc cho số ẩn bất kỳ, và quy tắc mang tên ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Colin Maclaurin" và "Matrices and determinants", MacTutor.*

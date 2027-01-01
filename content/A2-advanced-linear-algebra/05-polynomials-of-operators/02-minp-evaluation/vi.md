---
title: Thả cỗ máy vào công thức
form: 2
quote: "Con số không kèm x nghĩa là: cứ để yên, nhưng để yên to gấp bấy nhiêu lần."
by: "Ghi bằng bút chì ở mặt sau một tấm thẻ"
---

Chín giờ mười, Oliver định nhét một cỗ máy vào tấm thẻ công thức, và tấm thẻ rách toạc. Cỗ máy to bằng cái cối xay cà phê, còn chữ $x$ thì to bằng con ruồi.

Bà họa viên dán lại tấm thẻ, không trách một câu. Việc bà nhờ dễ hơn thế nhiều. Thế vào chỗ $x$ là một lần dùng máy, tức một nhịp. Thế vào chỗ $x^2$ là hai nhịp. Cỗ máy nhỏ trên bàn bà có hai mặt số, và tấm biển gắn trên máy ghi:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$$

Tấm biển là một ma trận, cho biết mỗi nhịp máy làm gì. Hai mặt số đang chỉ $(a,b)$ thì sau một nhịp sẽ chỉ $(2a+b,\ a+2b)$. Tấm thẻ đặt cạnh máy ghi $x^2-4x+3$.

## Ba lần đọc, một phép cộng

Trên bàn còn một hộp gỗ, từ hộp có dây nối tới từng mặt số. Đó là hộp ù. Hễ còn một mặt số chưa về 0 là hộp còn kêu ù ù, tất cả về 0 thì hộp mới im. Đặt một tờ giấy lên hộp cũng được, khi ấy hộp nghe các con số trên giấy. Bà họa viên cần yên tĩnh để kẻ những nét dài, nên công thức nào làm hộp im được thì bà quý lắm.

Alice đẩy một cú $(1,0)$, nghĩa là cho mặt số thứ nhất bắt đầu từ 1, mặt số thứ hai bắt đầu từ 0. Cô bé bấm nút hai lần và ghi lại ba lần đọc. Rồi cô làm đúng như tấm thẻ dặn: lấy 3 lần chính cú đẩy, $-4$ lần số đọc sau một nhịp, 1 lần số đọc sau hai nhịp. Cộng xong, cô đặt tờ giấy lên hộp.

| Cú đẩy | Sau một nhịp | Sau hai nhịp | Theo công thức |
| --- | --- | --- | --- |
| $(1,0)$ | $(2,1)$ | $(5,4)$ | $(5,4)-4\,(2,1)+3\,(1,0)=(0,0)$ |
| $(0,1)$ | $(1,2)$ | $(4,5)$ | $(4,5)-4\,(1,2)+3\,(0,1)=(0,0)$ |

![Hình 1. Công thức x² − 4x + 3 với cú đẩy (1, 0). Ba lần đọc được nhân với 3, −4 và 1, và tổng thì im lặng.](figs/01-vi.svg)

Cả hai lần hộp đều im. Giờ thì khỏi phải thử thêm cú đẩy nào. Cú nào cũng là một tổ hợp của hai cú này, chẳng hạn $(5,2)=5\,(1,0)+2\,(0,1)$. Mỗi nhịp máy là tuyến tính, nghĩa là ghép rồi mới bấm nút, hay bấm nút rồi mới ghép, cũng ra một kết quả. Vậy với $(5,2)$, công thức cho $5\cdot0+2\cdot0$, tức là 0.

## Con số không kèm x

Oliver muốn làm luôn một lần cho cả tấm biển. Ý ấy hay, vì thả một ma trận vuông vào công thức thì được một ma trận cùng cỡ. Hai nhịp là $A^2=\begin{pmatrix}5&4\\4&5\end{pmatrix}$, còn $-4A$ là $\begin{pmatrix}-8&-4\\-4&-8\end{pmatrix}$. Cộng lại thì được $\begin{pmatrix}-3&0\\0&-3\end{pmatrix}$. "Giờ thì cộng 3," Oliver nói, rồi cộng 3 vào cả bốn ô. Cậu được $\begin{pmatrix}0&3\\3&0\end{pmatrix}$, và hộp kêu ù ù.

"Số 3 trên thẻ làm gì với cú đẩy nhỉ?" Alice hỏi.

Số 3 lấy cú đẩy để nguyên như cũ, ba lần. Cỗ máy để nguyên mọi cú đẩy có tấm biển $I=\begin{pmatrix}1&0\\0&1\end{pmatrix}$, gọi là ma trận đơn vị. Vì thế số 3 trên thẻ chính là $3I$, trên đường chéo chính là 3, ngoài ra là 0. Một công thức theo $x$ trở thành một công thức theo $A$ như sau:

$$p(x)=x^2-4x+3\qquad p(A)=A^2-4A+3I=\begin{pmatrix}0&0\\0&0\end{pmatrix}$$

![Hình 2. Bước cuối làm theo hai kiểu. Oliver cộng 3 vào từng ô, còn ý của tấm thẻ là cộng 3 lần ma trận đơn vị.](figs/02-vi.svg)

::: {.verse}
**Con số đứng một mình**

| Mũ hai thì bấm hai lần,
| Riêng ba đứng lẻ, chẳng cần bấm chi.
| Cứ nguyên cú đẩy đem ghi,
| Nhân ba rồi cộng, còn gì nữa đâu.
:::

Một cỗ máy ghép theo kiểu ấy gọi là **đa thức của một toán tử**. Toán tử $T$ là ánh xạ tuyến tính từ một không gian vào chính nó, và $p(T)$ cũng lại là một toán tử trên không gian ấy.

## Hai nhân tử cùng làm việc

Công thức thì cắt được, và công thức này tách thành $x^2-4x+3=(x-1)(x-3)$. Thả cỗ máy vào, hai nhân tử thành

$$A-I=\begin{pmatrix}1&1\\1&1\end{pmatrix}\qquad A-3I=\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$$

Với các con số, tích bằng 0 thì phải có một thừa số bằng 0. Ở đây chẳng ma trận nào trong hai ma trận là ma trận 0. Thế mà nối tiếp nhau thì cú đẩy nào cũng im. Alice theo dõi cú đẩy $(5,1)$. Máy biến cú này thành $(11,7)$, vậy $A-I$ cho $(11,7)-(5,1)=(6,6)$. Máy biến $(6,6)$ thành $(18,18)$, vậy $A-3I$ cho $(18,18)-(18,18)=(0,0)$.

![Hình 3. Cú đẩy (5, 1) đi qua cả hai nhân tử. Mỗi mũi tên là một cú đẩy: A − I biến (5, 1) thành (6, 6), rồi A − 3I biến (6, 6) thành (0, 0).](figs/03-vi.svg)

Chuyện ấy có lý do. Nhân tử thứ nhất biến $(a,b)$ thành $(a+b,\ a+b)$, tức là luôn rơi vào đường thẳng của $(1,1)$. Trên đường thẳng này máy chỉ việc nhân 3, nên $A-3I$ cho 0. Những gì lọt qua nhân tử thứ nhất thì nhân tử thứ hai dập tắt hết.

## Cái nào trước?

Alice đổi chỗ hai nhân tử, hộp vẫn im. Đây không phải chuyện may rủi. Khai triển $(A-I)(A-3I)$ thì $A$ chỉ gặp $A$ và gặp $I$, mà nói "trước $A$, sau $A$" hay nói ngược lại thì cũng thế. Vì vậy ta tính với $A$ được như tính với $x$: nhân hai công thức trước rồi mới thả máy vào, hay thả máy vào trước rồi mới nhân, kết quả như nhau. Với hai công thức $p$, $q$ bất kỳ và một toán tử $T$:

$$p(T)\,q(T)=(pq)(T)=q(T)\,p(T)$$

Với hai cỗ máy khác nhau thì không đổi chỗ như thế được nữa. Lấy thêm $B=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ mà xem.

| $B$ trước, $A$ sau | $A$ trước, $B$ sau |
| --- | --- |
| $AB=\begin{pmatrix}2&3\\1&3\end{pmatrix}$ | $BA=\begin{pmatrix}3&3\\1&2\end{pmatrix}$ |

![Hình 4. Các nhân tử của công thức theo cùng một cỗ máy đổi chỗ được cho nhau. Hai cỗ máy khác nhau thì nói chung không đổi được.](figs/04-vi.svg)

Vậy nên $(A+B)(A-B)$ không phải là $A^2-B^2$. Hai số hạng ở giữa, $-AB$ và $BA$, không khử nhau.

## Nơi cỗ máy chỉ là một con số

Có những cú đẩy gần như chẳng phải tính gì. Máy biến $(1,1)$ thành $(3,3)$, còn $(1,-1)$ thì để nguyên. Đó là hai vector riêng, những mũi tên không chịu đổi hướng ở tập A1, với trị riêng 3 và 1. Trên $(1,1)$, một nhịp là nhân 3, hai nhịp là nhân 9, nên một công thức bất kỳ trên đó chỉ còn là con số tính được tại 3.

Lấy tấm thẻ khác, $p(x)=x^2-3x+1$. Ta có $p(3)=9-9+1=1$ và $p(1)=1-3+1=-1$. Vậy $p(A)$ phải giữ nguyên $(1,1)$ và lật ngược $(1,-1)$ thành $(-1,1)$. Tính bằng ma trận cũng ra như thế:

$$p(A)=A^2-3A+I=\begin{pmatrix}0&1\\1&0\end{pmatrix}$$

Đây là phép đổi chỗ hai mặt số. Chẳng ai ngờ phép ấy nằm sẵn trong cỗ máy này.

![Hình 5. Công thức x² − 3x + 1 của máy A là phép đổi chỗ. Công thức này giữ nguyên (1, 1) và lật ngược (1, −1), vì p(3) = 1 và p(1) = −1.](figs/05-vi.svg)

## Cú đẩy im lặng cho biết điều gì

Cỗ máy cuối cùng của buổi sáng có ba mặt số, và các con số ở đây là số thực. Hai mặt số đầu quay một phần tư vòng, mặt số thứ ba đứng yên. Một nhịp biến $(x,y,z)$ thành $(-y,x,z)$, hai nhịp thành $(-x,-y,z)$. Tấm thẻ $x^2+1$ cho $(-x,-y,z)+(x,y,z)=(0,0,2z)$, nên chỉ những cú đẩy có $z=0$ là im. Tấm thẻ $x-1$ cho $(-y-x,\ x-y,\ 0)$, nên chỉ những cú đẩy $(0,0,z)$ là im: nếu $x+y$ và $x-y$ cùng bằng 0 thì $x$ và $y$ đều bằng 0.

Tập thứ nhất là mặt sàn nơi máy quay, tập thứ hai là trục quay. Đang ở sàn thì vẫn ở sàn, đang ở trục thì vẫn ở trục. Theo cách gọi của chương 4, đó là hai phòng, tức hai **không gian con bất biến**.

![Hình 6. Phép quay một phần tư vòng với trục đứng yên. Công thức x² + 1 làm im mặt sàn, công thức x − 1 làm im trục quay. Cả hai đều là phòng.](figs/06-vi.svg)

Công thức nào cũng chỉ ra một phòng ư? Giả sử $p(T)$ làm im cú đẩy $v$. Thêm một nhịp nữa, cú đẩy là $Tv$, và $p(T)\,Tv=T\,p(T)v=T0=0$, vì $p(T)$ và $T$ đổi chỗ được cho nhau. Vậy $Tv$ cũng im. Tập hợp những gì $p(T)$ làm im, tức hạt nhân của $p(T)$, là một phòng của $T$. Phòng ấy có khi bé tí, chỉ chứa vector 0, có khi là cả ngôi nhà.

## Con đường đã đi

![Hình 7. Từ các nhịp máy đến các phòng.](figs/07-vi.svg)

Thả máy vào công thức được, miễn là số hạng tự do trở thành bội của ma trận đơn vị. Các công thức theo cùng một cỗ máy cộng được, nhân được, đổi chỗ được, và công thức nào cũng làm im một phòng.

::: {.verse}
**Hai tiếng ù**

| Máy đầu ù, máy sau ù,
| Nối nhau thì bỗng im ru cả phòng.
| Máy đầu dồn hết vào trong
| Một đường thẳng tắp, chẳng vòng đi đâu.
| Đường này gặp máy đằng sau,
| Cú nào cú nấy cùng nhau im rồi.
:::

Phòng vẽ yên ắng hẳn, và bà họa viên tranh thủ kẻ một nét dài hai mét. Rồi bà đặt bút xuống. Tấm thẻ $x^2-4x+3$ nằm sẵn ở đó từ đầu, chắc hẳn phải có người tìm ra. Cỗ máy nào cũng có một công thức làm máy im lặng chứ, và công thức ngắn nhất là công thức nào?

## Bí mật toán học

> **Đa thức của một toán tử.** Cho $T$ là toán tử trên không gian vector $V$ trên trường $F$, và $p(x)=a_0+a_1x+\cdots+a_kx^k$ là đa thức có hệ số trong $F$. Khi đó $p(T)=a_0I+a_1T+\cdots+a_kT^k$.
>
> **Quy tắc.** $(p+q)(T)=p(T)+q(T)$ và $(pq)(T)=p(T)\,q(T)$. Nói riêng, $p(T)$ và $q(T)$ giao hoán với nhau.
>
> **Vector riêng.** Nếu $Tv=\lambda v$ thì $p(T)v=p(\lambda)\,v$.
>
> **Các phòng.** Với mỗi đa thức $p$, hạt nhân của $p(T)$ là một không gian con bất biến của $T$.

"Giao hoán" nghĩa là làm cái nào trước cũng được. Hạt nhân là tập hợp mọi vector bị đưa về vector 0. Số $\lambda$ là trị riêng. Tất cả những điều này đúng trong không gian có số chiều bất kỳ, kể cả vô hạn chiều.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
| --- | --- | --- |
| $p(T)$ | Ba lần đọc, đem nhân rồi cộng | Làm ra máy mới từ các nhịp của máy cũ |
| Số hạng tự do | 3 lần cú đẩy để nguyên | Khỏi viết bốn số 3 như Oliver |
| Tích bằng 0 | Hai máy đều kêu ù, nối nhau thì im | Nhớ rằng không giản ước ma trận như số |
| Giao hoán | $A$ chỉ gặp $A$ | Tách nhân tử cả khi đã thả máy vào |
| $p(\lambda)$ | Trên đường thẳng ấy, máy chỉ nhân với một số | Tính công thức mà không cần ma trận |
| Hạt nhân của $p(T)$ | Mặt sàn và trục quay | Bấm nút mà tìm ra phòng |

## Thử nghĩ xem

1. Tính $A^2+2I$ với ma trận $A$ trong truyện, rồi suy ra các trị riêng của kết quả từ hai trị riêng 3 và 1 của $A$.
2. Cú đẩy của máy $D$ là các đa thức $a+bt+ct^2$ trên trường các phân số, và một nhịp biến cú đẩy thành đạo hàm $b+2ct$. Ở đây $t$ chỉ là một chữ trong cú đẩy, còn $x$ vẫn chỉ một nhịp máy. Công thức nào làm $D$ im lặng?
3. Ma trận $C$ thỏa mãn $C^2=I$. Có phải $C$ chỉ có thể là $I$ hoặc $-I$?

::: {.answers}
**Lời giải.** 1. $A^2+2I=\begin{pmatrix}7&4\\4&7\end{pmatrix}$. Trên $(1,1)$ kết quả là $3^2+2=11$, trên $(1,-1)$ là $1^2+2=3$. Thử lại: $(7+4,\ 4+7)=(11,11)$. 2. Công thức $x^3$. Một nhịp cho $b+2ct$, hai nhịp cho $2c$, ba nhịp cho 0. Công thức $x^2$ chưa đủ, vì còn lại $2c$. 3. Không. Phép đổi chỗ $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ cũng thỏa mãn. Ta có $(C-I)(C+I)=0$, nhưng tích hai ma trận có thể bằng 0 trong khi cả hai đều khác 0.
:::

## Ghi chú lịch sử

**Người lính pháo binh đi sắp xếp các quy tắc.** François-Joseph Servois đang là linh mục ở Besançon thì năm 1793 rời nhà thờ, vào quân đội. Ông trở thành sĩ quan, và trên đường hành quân, hễ rảnh là ông học toán. Năm 1814, ông đăng trên tạp chí của Gergonne một bài báo hỏi vì sao ta tính toán được với những phép như lấy đạo hàm cứ như với các con số. Muốn nói cho gọn, ông cần tên cho hai quy tắc, và ông chọn hai chữ mà ngày nay ta dịch là "giao hoán" và "phân phối". Ông cũng nêu ví dụ về những phép không giao hoán.

*Nguồn: J. J. O'Connor và E. F. Robertson, "François-Joseph Servois", MacTutor History of Mathematics Archive.*

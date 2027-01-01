---
title: Tháo ra, đảo lại, lắp vào
form: 2
quote: "Lần trước thừa ra hai mảnh. Tớ đã đặt chúng vào chỗ mà trông chúng vui nhất."
by: "Oliver, thợ đồng hồ được một buổi chiều"
---

Hễ chuông báo hiệu đánh lên là ai đứng gần giếng thang máy cũng lùi ba bước, và người đang bưng canh thì đặt bát xuống. Cái chuông đã cũ, có hai cái búa. Dạo này nó bắt đầu rè. Búa nào gõ cũng làm búa kia rung theo một chút, nên đáng lẽ nghe ra hai tiếng trong thì người ta lại nghe như ai lắc một ngăn kéo đầy thìa.

Hôm nay có thì giờ xem nó. Gian xưởng có năm mặt số vẫn đang chờ các trị riêng, mà bác Gilmirk thì chẳng có quy tắc nào tìm ra chúng. Thế là bác cho chuông nghỉ, trải một tấm vải xuống sàn buồng báo hiệu và để Oliver lấy bộ máy bên trong ra.

Phía sau bộ máy có một tấm biển nhỏ bằng đồng, cho biết hai cái búa phụ thuộc vào nhau thế nào:

$$A=\begin{pmatrix}2&1\\1&2\end{pmatrix}.$$

Mỗi cột thuộc về một cái búa. Đẩy búa thứ nhất một cú mạnh bằng $1$ thì chính nó đáp lại $2$, còn búa bên cạnh đáp lại $1$. Số $1$ nằm ngoài đường chéo chính là tiếng rè. Nếu chỗ ấy là $0$ thì búa nào lo việc búa nấy, và hai số trên đường chéo sẽ là hai trị riêng, tức là hai tiếng trong của chuông.

## Một phép quay và một tam giác

Bộ máy tháo ra được hai mảnh. Alice nhận ra kiểu này từ Chương 10 của A1: tấm biển nào cũng là một phép quay $Q$ nhân với một tam giác $R$. Phép quay ở đây là tấm biển không làm đổi độ dài nào, góc nào, nên kể cả tấm gương; trong sách nó tên là ma trận trực giao. Còn tam giác là tấm biển chỉ có số $0$ bên dưới đường chéo. Cột đầu của $A$ là $(2;1)$, dài $\sqrt5$. Vậy $Q$ là phép quay đưa phương thứ nhất vào phương của $(2;1)$. Phần còn lại là $R$:

$$\begin{pmatrix}2&1\\1&2\end{pmatrix}=\frac1{\sqrt5}\begin{pmatrix}2&-1\\1&2\end{pmatrix}\cdot\frac1{\sqrt5}\begin{pmatrix}5&4\\0&3\end{pmatrix}.$$

Có thể nhân lại để thử: $2\cdot5$ chia cho $5$ được $2$, và cứ thế.

![Hình 1. Tấm biển làm gì với một đường tròn, chia thành hai bước. Trước hết tam giác kéo dài và làm nghiêng, sau đó phép quay xoay nó đi.](figs/01-vi.svg)

Oliver đánh bóng hai mảnh đến khi soi được cả mũi mình trong đó. Rồi cậu vặn chúng lại với nhau. Đến lúc con ốc cuối cùng đã chặt, Alice mới hỏi có phải lúc nãy tam giác nằm ở bên kia không. Đúng thế thật. Cậu đã lắp thành $RQ$ chứ không phải $QR$, mà với các tấm biển thì hai thứ ấy khác nhau. Oliver nín thở. Bác Gilmirk gõ chuông.

Chuông bớt rè.

::: {.verse}
**Oliver chữa chuông**

| Mười giờ tháo chuông ra,
| Hai giờ lắp xong xuôi.
| Mảnh lẽ ra phía trước
| Cậu vặn ra sau rồi.
|
| "Lắp ngược là hỏng mất!"
| Oliver kêu trời.
| Chuông ngân lên một tiếng
| Trong hơn trước, lạ đời.
|
| Cậu lại sai như thế,
| Sai thêm mấy lượt liền.
| Cứ mỗi lần sai ấy
| Tiếng rè dần lặng yên.
:::

Alice tính xem bây giờ trên tấm biển ghi gì:

$$RQ=\frac15\begin{pmatrix}5&4\\0&3\end{pmatrix}\begin{pmatrix}2&-1\\1&2\end{pmatrix}=\begin{pmatrix}2{,}8&0{,}6\\0{,}6&1{,}2\end{pmatrix}.$$

Tiếng rè đã giảm từ $1$ xuống $0{,}6$. Thế là từ đó hai bạn cố ý làm như vậy: tháo ra, đảo lại, lắp vào. Đó là một vòng.

| Vòng | Góc trên | Tiếng rè | Góc dưới | Tổng hai góc |
|---:|---:|---:|---:|---:|
| 0 | 2 | 1 | 2 | 4 |
| 1 | 2,8 | 0,6 | 1,2 | 4 |
| 2 | 2,9756 | 0,2195 | 1,0244 | 4 |
| 3 | 2,9973 | 0,0740 | 1,0027 | 4 |
| 4 | 2,9997 | 0,0247 | 1,0003 | 4 |

![Hình 2. Ba con số của tấm biển qua từng vòng.](figs/02-vi.svg)

Hai góc tiến về $3$ và $1$. Với tấm biển nhỏ thì có thể thử lại bằng quy tắc cũ: trị riêng là nghiệm của $t^2-4t+3=(t-1)(t-3)$. Nhưng nãy giờ có ai giải phương trình nào đâu. Chỉ có người lắp sai một cái chuông bốn lần.

## Vẫn cái chuông ấy, nhìn từ chiếc ghế khác

Vì sao làm thế lại không ra hẳn một cái chuông khác? Từ $A=QR$, muốn được tam giác thì ta quay ngược lại. Đổi hàng thành cột trong bảng của một phép quay là được phép quay ngược, nên $R=Q^{\mathsf T}A$. Thay vào thứ tự mới:

$$RQ=Q^{\mathsf T}A\,Q.$$

Hãy đọc từ phải sang trái. Quay theo $Q$, để tấm biển cũ làm việc, rồi quay trở lại. Vẫn là cỗ máy ấy, chỉ có người mô tả nó đã xoay ghế. Trị riêng thuộc về cỗ máy, không thuộc về chiếc ghế. Vậy sau mỗi vòng chúng vẫn như cũ, và tổng $4$ với tích $3$ của chúng cũng thế. Tấm biển sau vòng 1 cho $2{,}8\cdot1{,}2-0{,}6\cdot0{,}6=3$.

Hóa ra Oliver chưa hề thay đổi cái chuông. Cậu đi vòng quanh nó, cho tới khi ngồi đúng chỗ dễ nghe ra hai tiếng nhất.

## Chiếc ghế xoay về đâu

Nhưng vì sao ghế lại xoay về phía này chứ không phải phía khác? Gọi các tấm biển là $A_0=A$, $A_1$, $A_2$, và các mảnh của từng vòng là $Q_1,R_1$ rồi $Q_2,R_2$. Khi đó $A=Q_1R_1$, và $R_1Q_1=A_1=Q_2R_2$. Vậy

$$\begin{gathered}A^2=Q_1R_1\,Q_1R_1=Q_1\,(R_1Q_1)\,R_1\\=Q_1Q_2\,R_2R_1.\end{gathered}$$

Với $A^3$ và mọi lũy thừa khác cũng thế. Tất cả các phép quay gộp lại, $Q_1Q_2\cdots Q_k$, nhân với một tam giác thì được $A^k$. Mà tam giác chỉ đưa phương thứ nhất thành một bội của chính nó. Vậy mũi tên thứ nhất của chiếc ghế đã xoay, tức là $Q_1Q_2\cdots Q_k$ đặt vào $(1;0)$, có cùng phương với $A^k$ đặt vào $(1;0)$. Việc đảo các mảnh đã dùng lại tấm biển cũ hết lần này đến lần khác:

$$(1;0)\to(2;1)\to(5;4)\to(14;13)\to\cdots$$

![Hình 3. Mũi tên thứ nhất của chiếc ghế sau 0, 1, 2 và 3 vòng, đều vẽ dài bằng nhau. Đường nét đứt là phương (1; 1).](figs/03-vi.svg)

Các mũi tên này ngả dần về $(1;1)$, phương mà tấm biển kéo dài $3$ lần, vì $A$ đưa $(1;1)$ thành $(3;3)$. Đó là phương pháp lũy thừa ở Chương 8 của A1. Phương $(1;-1)$ thì chỉ được nhân với $1$. Vậy qua mỗi vòng, tỉ số giữa phần lệch và phần đúng lại nhỏ đi $3$ lần.

Chuyện ấy thì liên quan gì đến tiếng rè? Giả sử mũi tên thứ nhất của chiếc ghế đã tới đúng phương $(1;1)$. Tấm biển chỉ kéo mũi tên này dài ra $3$ lần. Ai ngồi ở chiếc ghế ấy thì gọi nó là $(1;0)$, và thấy nó biến thành $(3;0)$. Vậy cột đầu trên tấm biển của người ấy là $(3;0)$, và ở chỗ của tiếng rè chỉ còn số $0$. Mũi tên càng gần $(1;1)$ thì tiếng rè càng nhỏ: $0{,}2195$, $0{,}0740$, $0{,}0247$, số sau chừng một phần ba số trước. Nhanh hay chậm là do tỉ số của hai trị riêng.

Nếu tấm biển có nhiều mặt số hơn thì mỗi số nằm ngay dưới đường chéo giảm theo tốc độ riêng. Hãy xếp các trị riêng theo độ lớn, $\lvert\lambda_1\rvert>\lvert\lambda_2\rvert>\cdots$. Nếu các độ lớn đều khác nhau, và lúc đầu không rơi vào một trong những trường hợp xui xẻo hiếm gặp, thì về lâu dài, số ở cột $j$ mỗi vòng giảm theo hệ số $\lvert\lambda_{j+1}/\lambda_j\rvert$. Điều này ta tạm tin cho đến tập C3.

## Nhích thước đi một chút

Với $3$ và $1$ thì mọi chuyện nhanh. Với $10$ và $9{,}9$ thì hệ số là $0{,}99$, và phải chừng $229$ vòng mới được thêm một chữ số, vì $0{,}99^{229}$ vào khoảng một phần mười.

Có một cách giúp. Hãy bớt cùng một số $s$ ở mọi số trên đường chéo. Mọi trị riêng cùng giảm đi $s$. Làm một vòng, rồi cộng trả lại $s$:

$$A-sI=QR,\qquad A'=RQ+sI.$$

Quay đi rồi quay lại thì $sI$ vẫn là $sI$, nên $A'$ vẫn bằng $Q^{\mathsf T}AQ$, vẫn cái chuông ấy. Nhưng tốc độ thì đã khác. Sau vòng 1, góc dưới ghi $1{,}2$, mà giá trị thật là $1$. Với **phép dịch** $s=1{,}2$, các trị riêng tạm thời là $1{,}8$ và $-0{,}2$, và tỉ số độ lớn của chúng là $\frac19$ thay cho $\frac13$. Thế là tiếng rè giảm từ $0{,}6$ xuống chừng $0{,}074$ chỉ trong một vòng. Không có phép dịch thì phải mất hai vòng. Nếu lần sau lại dịch theo góc dưới mới thì tiếng rè còn $0{,}0001$.

Vì sao chính góc cuối được lợi? Mũi tên thứ hai của chiếc ghế lúc nào cũng vuông góc với mũi tên thứ nhất, nên nó ngả về $(1;-1)$, phương có trị riêng nhỏ nhất. Sau phép dịch, trị riêng nhỏ nhất chính là trị riêng trước đó gần $s$ nhất. Vậy góc cuối tiến về trị riêng gần $s$ nhất, và $s$ càng gần thì nó tiến càng nhanh. Với những tấm biển lớn hơn cũng vậy.

![Hình 4. Số cuối cùng dưới đường chéo của một tấm biển năm mặt số, khi không có phép dịch và khi có phép dịch tốt. Tấm biển ấy có 5, 4, 3, 2, 1 trên đường chéo, số 1 ở mọi chỗ sát đường chéo và số 0 ở các chỗ khác. Trên trục đứng, mỗi vạch nhỏ hơn vạch trên nó một nghìn lần.](figs/04-vi.svg)

Oliver đang đà thắng lợi, muốn bắt đầu luôn bằng con số ở góc, tức là $s=2$ ngay với tấm biển đầu tiên. Khi ấy trên đường chéo còn lại $0$, bên cạnh là $1$. Một tấm biển như thế là tấm gương, và tam giác chẳng có việc gì làm. Vòng ấy trả lại $2$ và $2$, còn tiếng rè thì cùng lắm là đổi dấu. Vòng sau cũng chẳng khá hơn, và cứ thế mãi.

Thuốc chữa có tên là **phép dịch Wilkinson**. Lấy bốn số ở góc dưới bên phải làm một tấm biển nhỏ riêng. Phương trình của nó chỉ có bậc hai nên giải được. Trong hai nghiệm, chọn nghiệm gần con số ở góc cuối hơn, còn nếu hai nghiệm cách đều con số ấy thì chọn nghiệm nào cũng được. Với cái chuông thì cách này cho ngay $3$ hoặc $1$, vì ở đây góc ấy chính là cả tấm biển.

## Ba tấm gương cho năm mặt số

Giờ đến gian xưởng đang chờ. Tấm biển năm hàng có mười số nằm dưới đường chéo. Trước khi bắt đầu các vòng, người ta dùng gương tạo ra càng nhiều số $0$ càng tốt. Một tấm gương chỉ động đến các hàng từ 2 đến 5 thì để yên số trên cùng của cột 1. Nó có thể xoay bốn số bên dưới về cùng một phương, để số đầu trong bốn số nhận trọn độ dài, còn ba số kia thành $0$. Muốn vẫn là cỗ máy cũ thì phải dùng gương cả ở bên phải, và ở đó nó trộn các cột từ 2 đến 5. Nó không đụng đến cột 1, nên những số $0$ mới vẫn còn nguyên. Với năm mặt số, ba tấm gương như thế là đủ. Với $n$ mặt số thì cần $n-2$ tấm.

![Hình 5. Ba tấm gương. Ô trống là số 0, ô có màu có thể chứa số bất kỳ. Ô xanh nằm trên đường chéo hoặc phía trên nó, ô cam đậm nằm ngay dưới đường chéo. Các ô cam nhạt là chỗ cần dọn, mỗi tấm gương dọn một cột.](figs/05-vi.svg)

Cái còn lại là một **ma trận Hessenberg**: bên dưới đường chéo, chỉ đường xiên đầu tiên được phép có số. Sao không dọn nốt đường xiên ấy? Tấm gương làm việc đó phải động đến cả hàng 1. Thế rồi khi dùng ở bên phải, nó trộn cột 1 với các cột khác, và cột ấy lại đầy số như cũ.

Theo kiểu này thì chẳng ai có mẹo nào hay hơn. Giả sử có một danh sách gương bao giờ cũng dẫn đến tam giác, thì sau hữu hạn phép cộng, trừ, nhân, chia và khai căn, ta đọc được mọi trị riêng. Mà phương trình nào cũng là phương trình đặc trưng của một tấm biển nào đó. Vậy danh sách ấy sẽ là công thức nghiệm cho mọi phương trình bậc năm, còn Niels Henrik Abel (không phải Giáo sư Abel của chúng ta) đã chứng minh năm 1824 rằng không có công thức như thế. Chứng minh ấy thì ta tạm tin, nó nằm ở tập A5.

## Hết góc này đến góc khác

Đó là câu trả lời cho bác Gilmirk. Không quy tắc nào giải được phương trình thì ta cứ đi hết vòng này đến vòng khác, và mỗi vòng lại đến gần hơn. Các vòng giữ nguyên dạng Hessenberg nên tốn ít công; cứ lần theo các số $0$ là thử lại được điều này. Khi tiếng rè cuối cùng nhỏ đến mức so với các số xung quanh, máy coi nó như $0$, thì người ta ghi luôn $0$. Lúc ấy con số ở góc cuối là một trị riêng của một tấm biển gần như tấm của ta. Ghi nó lại, gạch hàng cuối và cột cuối, rồi làm tiếp với tấm biển nhỏ hơn. Việc này gọi là **cắt bớt** (deflation).

| Phần việc | Bao nhiêu lần |
|---|---|
| Gương | $n-2$ lần, rồi thôi hẳn |
| Vòng có phép dịch | Thường hai hay ba vòng cho mỗi trị riêng |
| Cắt bớt | Mỗi trị riêng một lần |

Cả cách tính này ổn định lùi, theo nghĩa của truyện trước. Điều này ta cũng tạm tin.

Trong ngăn kéo còn một tấm biển. Đó là phép quay một phần tư vòng, hàng trên ghi $0$ và $-1$, hàng dưới ghi $1$ và $0$. Nó vốn đã là phép quay, nên $R$ chẳng làm gì, và vòng nào cũng trả lại đúng tấm biển ấy. Phép quay này không giữ nguyên phương nào trong mặt phẳng, và các trị riêng $i$ và $-i$ của nó không phải số thực. Số thực nào cũng cách đều hai số ấy, nên dịch theo số thực thì chẳng số nào gần hơn số nào. John Francis đã tìm ra một kiểu vòng dùng hai phép dịch như thế cùng một lúc mà vẫn chỉ tính với số thực. Khi ấy hai số này ở lại cùng nhau trong một khối nhỏ hai hàng, và người ta đọc chúng từ đó.

Chiều tối, cái ống đã nhận đủ năm trị riêng, và chuông ngân lên hai tiếng trong. Rồi bên dưới có ai hắng giọng, hắng mãi. Người ấy bảo mình cũng có một tấm biển. Nó có một triệu mặt số. Người ấy không mang theo, vì chẳng tấm vải nào trải đủ cho nó. Làm gì đây với một tấm biển lớn đến mức không tháo ra được?

## Con đường đã đi

![Hình 6. Đường đi của truyện. Hàng trên cho biết vì sao cách này đúng, hàng dưới cho biết làm sao để nó nhanh.](figs/06-vi.svg)

Tháo ra rồi lắp theo thứ tự ngược lại chỉ làm xoay chiếc ghế. Chiếc ghế đi theo các lũy thừa của tấm biển. Vì thế, khi không có phép dịch, trị riêng lớn nhất lên trên cùng, trị riêng nhỏ nhất xuống dưới cùng. Gương làm phần việc nặng đúng một lần, còn phép dịch làm cho số vòng ít đi.

::: {.verse}
**Hết vòng này đến vòng kia**

| Tháo phép quay, tam giác,
| Rồi đổi chỗ cho nhau.
| Hai tiếng trong vẫn đó,
| Nào có mất đi đâu.
|
| Dịch thước gần đúng chỗ,
| Tiếng rè lặng rất mau.
| Khi không còn nghe nữa,
| Cắt góc, sang vòng sau.
:::

## Bí mật toán học

> **Một bước QR.** Cho $A$ là ma trận vuông thực và $s$ là số thực. Viết $A-sI=QR$ với $Q^{\mathsf T}Q=I$ và $R$ là ma trận tam giác trên. Khi đó
>
> $$A'=RQ+sI=Q^{\mathsf T}A\,Q,$$
>
> nên $A'$ có cùng các trị riêng với $A$.
>
> **Gộp các phép quay.** Khi không có phép dịch, $A^k=(Q_1\cdots Q_k)(R_k\cdots R_1)$.
>
> **Dạng Hessenberg.** Với mỗi ma trận thực $n\times n$ có $n-2$ phép phản xạ mà tích $Q$ của chúng làm cho $Q^{\mathsf T}AQ$ chỉ có số $0$ bên dưới đường xiên đầu tiên dưới đường chéo. Một bước QR làm bằng các phép quay trong hai tọa độ liền nhau thì giữ nguyên dạng này.
>
> **Tốc độ.** Giữ $s$ cố định, gọi $\lambda_n$ là trị riêng gần $s$ nhất và $\lambda_{n-1}$ là trị riêng gần thứ nhì. Nếu các khoảng cách đến $s$ đều khác nhau thì về lâu dài, số cuối cùng dưới đường chéo giảm theo hệ số
>
> $$\frac{\lvert\lambda_n-s\rvert}{\lvert\lambda_{n-1}-s\rvert}$$
>
> ở mỗi bước, trừ những cách bắt đầu xui xẻo hiếm gặp.

Chữ $I$ là tấm biển không làm gì, trên đường chéo toàn số $1$, còn $Q^{\mathsf T}$ là $Q$ đã đổi hàng thành cột. Khẳng định thứ nhất không cần điều kiện nào. Chỉ cần viết: $R=Q^{\mathsf T}(A-sI)$, nên $RQ+sI=Q^{\mathsf T}AQ-sQ^{\mathsf T}Q+sI$, và hai số hạng cuối triệt tiêu nhau. Tốc độ khi không có phép dịch cũng theo công thức ấy, với $s=0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $QR\to RQ$ | Cái chuông của Oliver | Dồn các số về đường chéo mà không giải phương trình |
| $Q^{\mathsf T}AQ$ | Ghế khác, chuông vẫn thế | Chắc rằng trị riêng không đổi |
| Dạng Hessenberg | Ba tấm gương cho năm mặt số | Làm mỗi vòng ít tốn công |
| Phép dịch | Nhích thước đi một chút | Làm số vòng ít đi |
| Cắt bớt | Góc cuối đứng một mình | Để có ngày xong việc |

Người ta cần đến trị riêng khi một cây cầu đung đưa, khi một phân tử rung lên dưới ánh sáng, khi cánh máy bay không được phép rung bần bật. Với những tấm biển cỡ vừa, hầu như các chương trình đều đi vòng như thế này.

## Thử nghĩ xem

1. Hãy làm một vòng, không có phép dịch, cho tấm biển có các hàng $(1;1)$ và $(1;0)$. Cột đầu dài $\sqrt2$. Thử lại kết quả bằng tổng và tích.
2. Một tấm biển có các trị riêng $8$, $4$ và $1$. Khi không có phép dịch, số nào trong hai số ngay dưới đường chéo tiến về $0$ chậm hơn? Mỗi số giảm theo hệ số nào?
3. Vì sao một vòng không bao giờ biến tấm biển đối xứng thành tấm biển không đối xứng?

::: {.answers}
**Lời giải.** 1. $Q$ có các cột $(1;1)$ và $(-1;1)$ chia cho $\sqrt2$, còn $R=Q^{\mathsf T}A$ có các hàng $(2;1)$ và $(0;-1)$ chia cho $\sqrt2$. Vậy $RQ$ có các hàng $(1{,}5;-0{,}5)$ và $(-0{,}5;-0{,}5)$. Tổng hai góc vẫn là $1$, và $1{,}5\cdot(-0{,}5)-0{,}25=-1$ đúng bằng $1\cdot0-1\cdot1$ lúc trước. 2. Số thứ nhất giảm theo hệ số $\frac48=\frac12$, số thứ hai theo hệ số $\frac14$. Vậy số thứ nhất chậm hơn. 3. Tấm biển mới là $Q^{\mathsf T}AQ$. Đổi hàng thành cột thì được $Q^{\mathsf T}A^{\mathsf T}Q$, và khi $A^{\mathsf T}=A$ thì đó vẫn là tấm biển ấy.
:::

## Ghi chú lịch sử

**Hai người cùng một lúc.** John Francis ở Anh gửi bài báo đầu tiên về thuật toán QR vào tháng 10 năm 1959. Vera Kublanovskaya ở Leningrad gửi bài của bà vào tháng 7 năm 1960, và các bài báo của bà ra mắt năm 1961 và 1962. Hai người bắt đầu độc lập với nhau, và đều xuất phát từ một cách tính có trước của Heinz Rutishauser, trong đó thay cho phép quay là một tam giác nữa. Năm 2000, cách tính của Francis đứng thứ sáu trong một danh sách mười thuật toán của thế kỷ.

*Nguồn: G. Golub và F. Uhlig, The QR algorithm: 50 years later, IMA Journal of Numerical Analysis 29 (2009).*

**Người không hề hay biết.** Sau các bài báo ấy, Francis rời ngành này, và từ năm 1972 ông làm kỹ sư hệ thống. Năm 2007, Gene Golub tìm được ông ở bờ biển phía nam nước Anh. Francis "hoàn toàn không hay biết và khá kinh ngạc" khi nghe người ta đã xây tiếp bao nhiêu điều trên công trình của mình.

*Nguồn: G. Golub và F. Uhlig, The QR algorithm: 50 years later, IMA Journal of Numerical Analysis 29 (2009).*

**Một ví dụ biết nói không.** Hồi còn đi học, Niels Henrik Abel tin rằng mình đã có công thức cho phương trình bậc năm. Nhà toán học Ferdinand Degen xin ông một ví dụ bằng số, và khi làm ví dụ ấy, Abel tự tìm ra chỗ sai của mình. Năm 1824 ông chứng minh rằng không có công thức nào như thế, rồi bỏ tiền túi ra in công trình.

*Nguồn: J. J. O'Connor và E. F. Robertson, Niels Henrik Abel, MacTutor History of Mathematics, University of St Andrews.*

---
title: Một góc toàn số 0
form: 2
quote: "Góc ấy chẳng có gì cả. Cháu nhớ đọc cho kỹ."
by: "bà Dunmirra dặn một vị khách cầm tấm biển"
---

Oliver đang đánh bóng một tấm biển đồng, và cậu đã làm việc ấy từ bữa sáng. Tấm biển thuộc về một cỗ máy nhỏ có hai mặt số, trên biển ghi:

$$T=\begin{bmatrix}2&1\\1&2\end{bmatrix}$$

Cậu có lý do hẳn hoi. Trên tấm biển của cỗ máy chuyển thùng hàng, hàng cuối có hai số 0, và chúng cho biết ngay cánh cửa nào đóng được. Tấm biển này thì không có số 0 nào. Nhưng tấm biển bẩn. Vậy hẳn số 0 nằm dưới lớp bẩn.

Đến mười giờ, tấm biển sáng choang, Oliver soi thấy cả mặt mình ở khoảng giữa số 2 và số 1. Vẫn chẳng có số 0 nào.

Thế thì cỗ máy này không có phòng nào ư? Alice thử vết phấn $(1;\ 1)$: vết phấn sang $(3;\ 3)$. Điểm ấy vẫn ở trên đường thẳng cũ, nên có thể đóng cửa đường thẳng theo $(1;\ 1)$. Cỗ máy có một căn phòng, mà tấm biển không hé một lời. Vì sao vậy?

## Đặt một thanh vào phòng

Tấm biển nói về cỗ máy *cùng với hai thanh*. Tấm này được viết theo hai thanh $(1;\ 0)$ và $(0;\ 1)$, mà cả hai đều nằm ngoài phòng. Vì thế tấm biển không nhìn thấy căn phòng.

Alice chọn hai thanh khác. Thanh thứ nhất, $\mathbf u=(1;\ 1)$, cô đặt vào trong phòng. Thanh thứ hai phải chỉ sang hướng khác, và cô chọn $\mathbf w=(0;\ 1)$. Rồi cô xem máy đưa mỗi thanh tới đâu, và đo kết quả bằng chính hai thanh mới:

| Thanh | Sang | Đo bằng $\mathbf u$ và $\mathbf w$ |
|---|---|---|
| $\mathbf u=(1;\ 1)$ | $(3;\ 3)$ | $3\mathbf u+0\mathbf w$ |
| $\mathbf w=(0;\ 1)$ | $(1;\ 2)$ | $1\mathbf u+1\mathbf w$ |

Như mọi khi, các số của mỗi thanh làm thành một cột của tấm biển (A1, Chương 3):

$$\begin{bmatrix}3&1\\0&1\end{bmatrix}$$

Số 0 đây rồi.

![Hình 1. Căn phòng là đường thẳng theo u. Thanh u sang 3u và ở lại trong phòng. Thanh w sang u + w và rời khỏi đường thẳng của mình.](figs/01-vi.svg)

Tấm biển này có thể đọc thành lời, từng cột một. Cột thứ nhất: để trả lời cho $\mathbf u$, máy cần ba $\mathbf u$ và không cần $\mathbf w$. Cột thứ hai: để trả lời cho $\mathbf w$, máy cần một $\mathbf w$ và thêm một $\mathbf u$. Số 0 ở góc dưới là cánh cửa của căn phòng. Số 1 ở góc trên cho biết thanh kia không có cánh cửa như thế. Từ giờ ta nói một thanh *nhờ* thanh khác nếu kết quả của nó cần đến thanh kia. Vậy $\mathbf w$ nhờ $\mathbf u$, còn $\mathbf u$ không nhờ $\mathbf w$.

::: {.verse}
**Khăn lau và hai thanh**

| Lau từ lúc mới bình minh
| Biển đồng soi rõ bóng mình, chưa thôi.
| Bốn con số vẫn đang ngồi,
| Số không chẳng thấy, đổi mười chiếc khăn.
|
| Hai thanh cô xách lại gần,
| Một thanh đặt lọt vào phần phòng trong.
| Đo xong, chép lại hai dòng,
| Góc kia đã có một vòng tròn xoe.
:::

## Ai nhờ ai

Với ba thanh, trò chơi thú vị hơn. Dưới đây là một tấm biển viết theo các thanh $\mathbf e_1$, $\mathbf e_2$, $\mathbf e_3$:

$$\begin{bmatrix}1&2&0\\0&3&0\\4&5&6\end{bmatrix}$$

Tấm biển có ba số 0, nằm rải rác như xô với chổi. Những thanh nào có phòng? Mỗi cột cho biết thanh của nó phải nhờ ai.

| Thanh | Kết quả | Phải nhờ |
|---|---|---|
| $\mathbf e_1$ | $\mathbf e_1+4\mathbf e_3$ | chính mình và $\mathbf e_3$ |
| $\mathbf e_2$ | $2\mathbf e_1+3\mathbf e_2+5\mathbf e_3$ | cả ba |
| $\mathbf e_3$ | $6\mathbf e_3$ | chỉ chính mình |

Một nhóm thanh có phòng nếu không ai trong nhóm phải nhờ một thanh ở ngoài. Vậy $\mathbf e_3$ có một phòng cỡ 1. Hai thanh $\mathbf e_1$ và $\mathbf e_3$ có một phòng cỡ 2, vì $\mathbf e_1$ chỉ nhờ đến hai thanh này. Hai thanh $\mathbf e_1$ và $\mathbf e_2$ thì không, vì cả hai đều nhờ $\mathbf e_3$. Hai thanh $\mathbf e_2$ và $\mathbf e_3$ cũng không, vì $\mathbf e_2$ nhờ $\mathbf e_1$.

Bây giờ ta chép lại chính cỗ máy ấy, với các thanh xếp theo thứ tự của các phòng: trước hết $\mathbf e_3$, rồi $\mathbf e_1$, rồi $\mathbf e_2$. Không số nào thay đổi, mỗi số chỉ dời chỗ theo thanh của mình:

![Hình 2. Bên trái, các mũi tên cho biết ai nhờ ai. Bên phải là chính các số ấy, theo thứ tự e3, e1, e2. Mọi số 0 giờ đều nằm ở góc dưới bên trái.](figs/02-vi.svg)

Vậy là xếp trước hay xếp sau cũng quan trọng. Nếu trong ví dụ đầu Alice xếp $\mathbf w$ trước $\mathbf u$, số 0 sẽ nằm ở góc trên bên phải. Mọi người quy ước xếp các thanh của phòng lên trước, để ai cũng tìm số 0 ở cùng một góc.

## Bốn khối

Với những không gian lớn hơn, người ta kẻ một chữ thập trên tấm biển. Cho $U$ là một không gian con cỡ $m$. Ta chọn một cơ sở của $U$, xếp các thanh ấy lên trước, rồi thêm các thanh khác, sinh ra một không gian con bù $W$. Chữ thập ngăn hai nhóm với nhau, và với $U$ nào ta cũng có bốn khối:

$$\begin{bmatrix}A&B\\C&D\end{bmatrix}$$

Khối $A$ cho biết các thanh của $U$ nhờ nhau ra sao, khối $D$ cho biết điều ấy về các thanh còn lại. Khối $B$ cho biết các thanh còn lại nhờ $U$ bao nhiêu. Khối $C$ cho biết $U$ nhờ các thanh còn lại bao nhiêu. Trên tấm biển đầu tiên của Oliver, lấy $(1;\ 0)$ làm thanh của $U$ thì $C$ là số 1, và đường thẳng theo $(1;\ 0)$ không phải là phòng. Vậy $C$ toàn số 0 khi và chỉ khi $U$ bất biến. Khi ấy $A$ là cỗ máy ở trong $U$, tức là thu hẹp của cỗ máy lớn.

![Hình 3. Bốn khối khi U là một căn phòng: khối C toàn số 0. Các hàng đầu cho biết một kết quả cần bao nhiêu từ các thanh của U.](figs/03-vi.svg)

Còn nếu $B$ cũng toàn số 0? Khi ấy trong $W$ không ai nhờ $U$, và $W$ cũng là một căn phòng. Cỗ máy vừa đánh bóng làm được điều này, nếu ta chọn thanh thứ hai khéo hơn. Lấy $(1;\ -1)$: máy đưa thanh này tới $(2-1;\ 1-2)=(1;\ -1)$, tức là về chính chỗ cũ. Với hai thanh $(1;\ 1)$ và $(1;\ -1)$, tấm biển là

$$\begin{bmatrix}3&0\\0&1\end{bmatrix}$$

Nhưng đừng trông chờ lần nào cũng được như thế. Cỗ máy có hai hàng $1\ 1$ và $0\ 1$ đưa $(x;\ y)$ tới $(x+y;\ y)$. Đường thẳng theo $(1;\ 0)$ là một phòng của máy. Giả sử còn một đường thẳng khác cũng là phòng, và lấy một vector $(x;\ y)$ trên đường ấy. Ở đây $y$ khác 0. Số thứ hai giữ nguyên là $y$, nên đường thẳng ấy chỉ có thể được kéo giãn với hệ số 1, và $(x;\ y)$ phải đứng yên tại chỗ. Vậy mà số thứ nhất lại đổi từ $x$ thành $x+y$. Do đó không có đường thẳng thứ hai, dù ta thử thanh nào, và góc $B$ không bao giờ dọn sạch được.

![Hình 4. Màu đen: một số thanh. Đường chấm màu xám nối ngọn của mỗi thanh với ngọn của kết quả. Kết quả màu cam đã rời khỏi đường thẳng của thanh, các đường màu xanh lá là phòng, mũi tên xanh lá là kết quả 3u.](figs/04-vi.svg)

## Phần còn lại, khi không nhìn vào phòng

Riêng khối $A$ đã là một cỗ máy. Khối $D$ thì sao? Các thanh của $W$ không ở yên trong nhóm mình, nên $D$ không phải là một thu hẹp. Nhưng thử nghĩ đến một người chẳng quan tâm gì đến $U$. Với người ấy, hai điểm chỉ khác nhau một vector của $U$ thì trông như nhau. Ở Chương 2, những điểm như thế nằm chung trên một nan mành, và các nan mành chính là các vector của một không gian mới, không gian thương $V/U$. Mỗi nan gồm mọi điểm chỉ hơn kém nhau một vector của $U$.

Với cỗ máy vừa đánh bóng, các nan chạy dọc theo $(1;\ 1)$. Hai điểm $(0;\ 1)$ và $(1;\ 2)$ nằm trên cùng một nan. Sau một nhịp, chúng sang $(1;\ 2)$ và $(4;\ 5)$. Hai điểm này khác nhau $(3;\ 3)$, nên lại nằm trên cùng một nan. Cả nan sang trọn một nan, và thế là cỗ máy cũng chạy được trên các nan.

Được như vậy là nhờ $U$ là một căn phòng. Nếu hai điểm khác nhau một vector của $U$ thì hai kết quả khác nhau đúng kết quả của vector ấy, mà kết quả này vẫn ở trong $U$. Hãy thử với các nan theo $(1;\ 0)$, một đường thẳng không phải là phòng. Hai điểm $(0;\ 1)$ và $(1;\ 1)$ nằm trên cùng một nan. Chúng sang $(1;\ 2)$ và $(3;\ 3)$, khác nhau $(2;\ 1)$. Chiếc nan đã bị xé đôi, và chẳng có cỗ máy nào trên các nan cả.

![Hình 5. Hai vết phấn trên một nan. Bên trái, các nan chạy dọc theo căn phòng, và hai vết phấn lại ở chung một nan; vết màu cam bắt đầu ở nơi vết màu xanh tới. Bên phải, các nan chạy dọc theo (1; 0), và hai vết phấn bị tách ra.](figs/05-vi.svg)

Nan của $\mathbf w$ sang nan của $\mathbf u+\mathbf w$, mà đó cũng chính là nan của $\mathbf w$. Vậy trên các nan, máy kéo giãn với hệ số 1, và đó là số ghi trong khối $D$. Bao giờ cũng thế: $D$ là tấm biển của **toán tử thương**, tức là cỗ máy dưới mắt một người không nhìn vào phòng.

## Giờ thì tính được gì

Một cỗ máy lớn đã trở thành hai cỗ máy nhỏ hơn, $A$ và $D$. Bên trong phòng, thể tích được nhân với $\det A$, theo hướng cắt ngang các nan thì nhân với $\det D$, và tất cả là nhân với cả hai số ấy. (Số nằm giữa 0 và 1 làm thể tích nhỏ đi, còn dấu trừ thì lật ngược.) Do đó

$$\det\begin{bmatrix}A&B\\0&D\end{bmatrix}=\det A\cdot\det D$$

và $B$ không góp phần nào: khối này chỉ đẩy mọi thứ trượt theo nan, mà trượt như vậy thì thể tích không đổi. Với cỗ máy vừa đánh bóng, ta được $3\cdot1=3$, còn tấm biển cũ cho $2\cdot2-1\cdot1=3$. Đa thức đặc trưng ở A1, Chương 8 cũng là một định thức, định thức của $xI-T$. Tấm biển này cũng có đúng góc số 0 ấy: $x$ chỉ đứng trên đường chéo chính, đường chéo không chạy qua góc, mà $0-0=0$. Vậy đa thức tách thành hai thừa số. Ở đây là $(x-3)(x-1)$, một của căn phòng và một của các nan.

| Cỗ máy | Phòng | Thừa số của phòng | Thừa số của nan |
|---|---|---|---|
| Máy vừa đánh bóng | đường thẳng theo $(1;\ 1)$ | $x-3$ | $x-1$ |
| Máy có ba thanh | $\mathbf e_1$ và $\mathbf e_3$ | $(x-6)(x-1)$ | $x-3$ |
| Máy chuyển thùng hàng ở truyện 4.3 | mặt sàn | $x^2-2x+2$ | $x-2$ |

Ở hàng cuối, mỗi nan là một độ cao. Người nào chỉ để ý thùng hàng ở cao bao nhiêu sẽ thấy một cỗ máy chỉ có một con số, và số ấy là 2.

## Con đường đã đi

![Hình 6. Từ một tấm biển không có số 0 đến hai cỗ máy nhỏ hơn.](figs/06-vi.svg)

Oliver treo tấm biển lên chiếc đinh cũ. Trên biển vẫn là $2\ 1$ ở trên $1\ 2$. Cỗ máy này có hai đường thẳng, và đặt lên mỗi đường một thanh thì máy tách thành hai con số đơn lẻ, 3 và 1. Cỗ máy kia vẫn nằm trên bàn thợ, cỗ máy có $1\ 1$ ở trên $0\ 1$. Với một cỗ máy chỉ có một đường thẳng để đưa ra thì phải làm sao?

## Bí mật toán học

> Cho $T$ là một toán tử tuyến tính trên không gian $V$ có số chiều $n$. Cho $U$ là một không gian con có số chiều $m$ với $0<m<n$. Cho $\mathcal B$ là một cơ sở của $V$ bắt đầu bằng một cơ sở của $U$, và gọi $W$ là không gian con sinh bởi các vector còn lại của cơ sở.
>
> $U$ bất biến đối với $T$ khi và chỉ khi
>
> $$[T]_{\mathcal B}=\begin{bmatrix}A&B\\0&D\end{bmatrix}$$
>
> với khối $A$ cỡ $m\times m$. Khi ấy $A$ là ma trận của thu hẹp $T|_U$. Không gian con bù $W$ cũng bất biến khi và chỉ khi có thêm $B=0$.
>
> **Toán tử thương.** Nếu $U$ bất biến, $T/U$ đưa lớp kề $\mathbf v+U$ tới $T\mathbf v+U$. Kết quả không phụ thuộc vào việc chọn $\mathbf v$ nào trong lớp kề, và $D$ là ma trận của $T/U$.
>
> **Tích.** $\det T=\det A\cdot\det D$, và đa thức đặc trưng của $T$ là tích của hai đa thức đặc trưng của $T|_U$ và $T/U$.

$[T]_{\mathcal B}$ là tấm biển của $T$, viết theo các thanh của $\mathcal B$. Lớp kề $\mathbf v+U$ là một nan: mọi vector chỉ khác $\mathbf v$ một vector của $U$. Số 0 trong tấm biển là cả một khối toàn số 0, có $n-m$ hàng và $m$ cột.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Xếp thanh của phòng lên trước | Thanh đầu nằm trong phòng, số 0 hiện ra | Để thấy không gian con bất biến trên tấm biển |
| Khối số 0 | $U$ không bao giờ nhờ các thanh khác | Một cánh cửa đọc được bằng mắt |
| Khối $B$ | Các thanh khác nhờ $U$ | Để biết phần còn lại có là phòng không |
| Thứ tự các thanh | Vẫn các số ấy, số 0 dồn vào một góc | Để gom các số 0 rải rác |
| Toán tử thương | Cả nan sang trọn một nan | Phần còn lại của máy, khi không nhìn vào phòng |
| Tích | Một thừa số cho phòng, một cho các nan | Để tìm trị riêng từng bước nhỏ |

## Thử nghĩ xem

1. Một tấm biển có hai hàng $4\ 1$ và $2\ 3$. Hãy chứng tỏ rằng đường thẳng theo $(1;\ 1)$ là một căn phòng, và viết tấm biển theo hai thanh $(1;\ 1)$ và $(0;\ 1)$. Các trị riêng là gì?
2. Một tấm biển viết theo $\mathbf e_1,\mathbf e_2,\mathbf e_3$ có các hàng $1\ 0\ 2$, rồi $3\ 4\ 5$, rồi $0\ 0\ 6$. Ai nhờ ai? Hãy xếp các thanh theo một thứ tự đưa mọi số 0 xuống dưới đường chéo chính.
3. Cho cỗ máy vừa đánh bóng chạy hai nhịp. Với hai thanh $(1;\ 1)$ và $(0;\ 1)$, số 0 có còn ở góc cũ không? Hãy trả lời trước khi tính.

::: {.answers}
**Lời giải.** 1. $(1;\ 1)$ sang $(5;\ 5)$, nên đường thẳng ấy là một căn phòng. $(0;\ 1)$ sang $(1;\ 3)=1\cdot(1;\ 1)+2\cdot(0;\ 1)$. Tấm biển có hai hàng $5\ 1$ và $0\ 2$, và các trị riêng là 5 và 2. 2. $\mathbf e_1$ nhờ chính mình và $\mathbf e_2$, $\mathbf e_2$ chỉ nhờ chính mình, $\mathbf e_3$ nhờ cả ba. Thứ tự là $\mathbf e_2$, $\mathbf e_1$, $\mathbf e_3$, và tấm biển có các hàng $4\ 3\ 5$, rồi $0\ 1\ 2$, rồi $0\ 0\ 6$. 3. Vẫn còn. Thứ gì không rời phòng sau một nhịp thì cũng không rời phòng sau hai nhịp. Phép tính cho cùng kết quả: bình phương của tấm biển có hai hàng $9\ 4$ và $0\ 1$.
:::

## Ghi chú lịch sử

**Ông bảo là chẳng mới.** Cỗ máy trên các nan thuộc về một họ ý tưởng rộng hơn: tách một vật thành phần bên trong và phần thương. Với nhóm (chẳng hạn các phép dời hình đưa một hình vuông về trùng với chính nó), Otto Hölder đã viết về phần thương trên tạp chí Mathematische Annalen năm 1889. Đó là nơi đầu tiên khái niệm này hiện ra rành mạch trên giấy. Hölder không nhận công về mình. Ông nói rằng khái niệm ấy không mới cũng không khó, chỉ là chưa được coi trọng đúng mức.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Otto Ludwig Hölder", MacTutor, Đại học St Andrews.*

**Những căn phòng trong một con tàu.** Tàu Titanic được ngăn bằng 15 bức vách chạy ngang thân tàu, và những cánh cửa trên vách có thể đóng từ phía trên. Người ta tính rằng tàu vẫn nổi khi hai phòng kề nhau bất kỳ ngập nước. Đêm 14 tháng 4 năm 1912, băng làm thủng sáu phòng gần mũi tàu. Trong báo cáo điều tra còn một chi tiết nữa: cánh cửa của một hầm than đã chặn nước chừng một giờ, cho đến khi nước phía sau dâng quá cao và cánh cửa bật tung.

*Nguồn: British Wreck Commissioner's Inquiry, "Report on the Loss of the Titanic", 1912, trong Titanic Inquiry Project.*

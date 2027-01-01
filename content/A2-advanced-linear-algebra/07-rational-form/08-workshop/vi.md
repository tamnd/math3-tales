---
title: Ngày mở cửa ở kho khuôn
form: 2
quote: "Cháu chỉ muốn xem nó chạy thế nào thôi. Giờ thì nó không chạy nữa ạ."
by: "Một vị khách nhỏ, tay cầm con ốc"
---

Mỗi năm một lần, bà thợ khuôn cho khách vào kho mà không đòi phiếu. Bà đội cái mũ có đèn, giấu cây kéo lớn lên nóc tủ rồi đứng canh bên dãy ngăn kéo. Trên bàn có một cỗ máy ba mặt số, một khay nướng bánh kèm nắm đậu khô và một tấm bảng đen. Thứ gì cũng được sờ. Riêng Oliver được dặn là đừng ngồi lên cái gì cả.

## Phòng thí nghiệm

### 1. Một cú gõ cho ba mặt số

Trên bàn là hai tấm biển chỉ khác nhau đúng một con số. Ở mục 7.2 ta đã biết **căn phòng** của một cú gõ: tất cả những gì pha được từ cú gõ và các nhịp tiếp theo. Căn phòng có bao nhiêu chiều mà máy có bấy nhiêu mặt số thì cú gõ đã đánh thức cả cỗ máy.

$$\begin{pmatrix}2&1&0\\0&2&0\\0&0&3\end{pmatrix}\qquad\begin{pmatrix}2&1&0\\0&2&0\\0&0&2\end{pmatrix}$$

::: {.play #one-knock}
![](figs/01-vi.svg)

**Cú gõ nào đánh thức cả ba mặt số?** Hãy chọn một tấm biển, chỉnh mỗi mặt số thành 0 hoặc 1, rồi đoán xem căn phòng có mấy chiều. Đoán xong thì các nhịp mới hiện ra.

Trên giấy thì làm thế này. Viết cú gõ thành một cột, rồi cho máy chạy hai nhịp, được ba cột đứng cạnh nhau. Nếu cả ba cùng là bội của một cột thì căn phòng có một chiều. Nếu chúng nằm trong một mặt phẳng thì có hai. Nếu định thức khác $0$ thì có ba. Mỗi tấm biển có bảy cú gõ với $0$ và $1$, nên hai người có thể chia nhau làm.
:::

Cả mười bốn trường hợp được in ở cuối trang, cùng với kết quả của hai thí nghiệm kia. Hãy thử tìm cho tấm biển thứ nhất một cú gõ dùng được mà lười nhất có thể. Rồi tìm một cú cho tấm thứ hai, và đừng bỏ cuộc sớm quá.

### 2. Hạt đậu trong khay nướng bánh

Bạn cần một khay nướng bánh có $3$ hàng, mỗi hàng $4$ ô, và một nắm đậu khô. Vẽ mười hai ô lên giấy cũng được. Đặt một hạt đậu vào ô trên cùng bên trái. Từ đó, mỗi bước đi xuống một ô và sang phải một ô, rồi bỏ vào một hạt. Đi quá mép thì vòng lại từ mép đối diện. Gặp ô đã có đậu thì dừng.

Sẽ có bao nhiêu ô có đậu? Hãy đoán trước đã. Sau đó lấy khăn bếp che đi một hàng, còn lại $2$ hàng, mỗi hàng $4$ ô, và làm lại từ đầu. Lần này bạn đoán bao nhiêu?

![Hình 1. Mấy bước đầu trong hai cái khay. Phần còn lại là của bạn.](figs/02-vi.svg)

### 3. Bày bừa cho người khác đoán

Trò này hai người chơi. Một người viết lên bảng một bảng số gọn gàng có hai hàng, chẳng hạn với $2$ và $6$ trên đường chéo. Rồi người ấy lén bày bừa ra bằng những phép được phép làm: cộng một bội của hàng này vào hàng kia, hoặc làm vậy với cột. Sau ba bốn lần như thế, người kia nhận bảng và phải nói ra hai con số ban đầu. Lần ngược lại từng bước thì lâu lắm. Có một cách nhanh hơn, chẳng phải động vào bảng lần nào. Từ cái mớ ấy, bạn sẽ tính hai con số nào?

![Hình 2. Một bảng gọn gàng, và cái mớ có được sau ba lần bày bừa.](figs/03-vi.svg)

## Câu đố

Mấy câu đầu thì dễ. Hai câu cuối thì nên tìm cái gì mà ngồi, miễn không phải khay nướng bánh.

1. Trên máy xoay một phần tư vòng, phiếu nào có dạng $a+bx$ biến $(1,0)$ thành $(-4,9)$? Hãy tìm thêm một phiếu nữa giao đúng món hàng ấy.
2. Viết ma trận đồng hành của $(x-1)^3$. Gõ vào mặt số 1 rồi dùng ba nhịp để kiểm tra rằng công thức nằm ngay trên biển.
3. Ba mặt số đứng thành vòng, cứ mỗi nhịp thì mỗi mặt số chuyền con số của mình cho mặt số kế tiếp. Một cú gõ có đánh thức được máy này không? Có cú gõ nào khác $\mathbf 0$ mà không ra khỏi được một chiều không?
4. Trong bốn tấm biển sau, những tấm nào thuộc về cùng một ngăn kéo?

   $$\begin{pmatrix}1&1\\0&1\end{pmatrix}\quad\begin{pmatrix}1&0\\0&1\end{pmatrix}\quad\begin{pmatrix}2&1\\-1&0\end{pmatrix}\quad\begin{pmatrix}0&-1\\1&2\end{pmatrix}$$

5. Một tấm nhãn ghi $x+1,\ (x+1)(x-2),\ (x+1)(x-2)^2$. Máy có bao nhiêu mặt số? Đa thức tối tiểu và đa thức đặc trưng là gì? Cần mấy cú gõ, và cây kéo cắt ra những mảnh nào?
6. Hãy dọn bảng có hai hàng $x,\ x^2$ và $x^3,\ x^5$ bằng hai phép.
7. Trên số thực, có bao nhiêu cỗ máy bốn mặt số khác nhau với đa thức đặc trưng $(x^2+1)^2$? Còn với $x^2(x-1)^2$ thì có bao nhiêu?
8. Một cú gõ $v$ đánh thức cả cỗ máy $A$. Một cỗ máy $S$ khác thì không kén thứ tự: cho $S$ chạy trước rồi đến một nhịp của $A$, hay làm ngược lại, đều ra như nhau. Hãy chứng tỏ $S$ là một công thức theo $A$, tức là pha từ việc đứng yên và các nhịp của $A$.
9. Trong một ngôi nhà rất nhỏ chỉ có hai số $0$ và $1$, với $1+1=0$. Bà thợ khuôn muốn mỗi cỗ máy ba mặt số có một ngăn kéo. Bà cần bao nhiêu ngăn? Hãy đếm nhãn, đừng đếm biển.

::: {.answers}
**Lời giải.**

1. Một nhịp đưa $(1,0)$ tới $(0,1)$. Vậy phiếu là $-4+9x$. Vì $x^2+1$ cho ra $\mathbf 0$ nên có thể cộng thêm vào, và $x^2+9x-3$ giao đúng món hàng ấy.
2. $(x-1)^3=x^3-3x^2+3x-1$. Cột cuối là $1,-3,3$, các số $1$ nằm ngay dưới đường chéo chính. Sau cú gõ, các mặt số chỉ $(1,0,0)$, $(0,1,0)$, $(0,0,1)$, rồi $(1,-3,3)$. Đó là một lần cú gõ, trừ ba lần nhịp thứ nhất, cộng ba lần nhịp thứ hai.
3. Được. Cú gõ vào mặt số 1 đi sang mặt số 2 rồi mặt số 3, nên tới được mọi chỗ. Sau ba nhịp thì về chỗ cũ, và nhãn là $x^3-1$. Còn cú gõ $(1,1,1)$ thì chẳng thay đổi gì, cứ nằm trên đường thẳng của mình.
4. Tấm thứ nhất, thứ ba và thứ tư. Cả bốn đều có đa thức đặc trưng $(x-1)^2$. Tấm thứ hai để mọi thứ nguyên chỗ cũ, nên nhãn là $x-1,\ x-1$. Ba tấm kia thì không thế, nên đa thức tối tiểu là $(x-1)^2$, và cả tấm nhãn chỉ ghi có vậy.
5. Các bậc là $1+2+3=6$, vậy máy có sáu mặt số. Đa thức tối tiểu là mục cuối, $(x+1)(x-2)^2$. Đa thức đặc trưng là tích, $(x+1)^3(x-2)^3$. Cần ba cú gõ, mỗi mục một cú. Các mảnh là ba lần $x+1$, rồi $x-2$ và $(x-2)^2$.
6. Lấy hàng 2 trừ đi $x^2$ lần hàng 1, ở hàng 2 còn lại $0$ và $x^5-x^4$. Rồi lấy cột 2 trừ đi $x$ lần cột 1. Trên đường chéo là $x$ và $x^5-x^4$, và $x$ là ước của đa thức thứ hai. Tích $x^6-x^5$ bằng đúng định thức lúc đầu.
7. Hai và bốn. Với $x^2+1$, số mũ $2$ có thể là một mảnh hay hai mảnh, nên các nhãn là $(x^2+1)^2$ và $x^2+1,\ x^2+1$. Ở trường hợp sau, $x$ có hai cách chọn như vậy, $x-1$ cũng thế, chẳng liên quan gì nhau, nên có $2\cdot2=4$.
8. Vì $v$ đánh thức $A$, mũi tên nào cũng là một công thức $q$ áp vào $v$. Mũi tên $Sv$ cũng vậy, chẳng hạn đó là $p$ áp vào $v$. Lấy một mũi tên bất kỳ, tức là $q$ áp vào $v$. Vì $S$ không kén thứ tự, $S$ biến mũi tên ấy thành $q$ áp vào $Sv$, tức là $q$ và $p$ áp vào $v$. Hai công thức thì đổi thứ tự cho nhau được, nên kết quả là $p$ áp vào mũi tên ban đầu. Vậy với mọi mũi tên, $S$ làm đúng việc mà $p$ làm.
9. Mười bốn. Nếu nhãn chỉ có một mục, mục ấy bậc $3$ và có ba hệ số tự do, được $2\cdot2\cdot2=8$ nhãn. Nếu có hai mục thì mục đầu là $x$ hoặc $x+1$, mục sau bằng mục đầu nhân với $x$ hoặc $x+1$, được $4$. Nếu có ba mục thì cả ba bằng nhau, cùng là $x$ hoặc cùng là $x+1$, được $2$. Có tới $512$ tấm biển, nhưng chỉ cần $8+4+2=14$ ngăn kéo.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| $x$ nhân với một mũi tên là gì? | Một nhịp của máy | Hai thứ khác không nhân với nhau vẫn có thể ra $\mathbf 0$ |
| Một cú gõ tới được bao xa? | Tới khi có nhịp pha được từ các nhịp trước | Số chiều nhiều nhất bằng bậc của $m$ |
| Dọn một bảng thế nào? | Bằng những phép có đường về, tới khi mục trước là ước của mục sau | Chỉ làm với số chính xác |
| Khi nào hai tấm biển là một máy? | Khi hai tấm nhãn giống nhau | $m$ và $\chi$ giống nhau thì chỉ đủ khi máy có không quá ba mặt số |
| Tấm biển gọn gàng có gì? | Mỗi mục trên nhãn một khối | Mục trước phải là ước của mục sau |
| Nghe máy làm gì bằng cách nào? | Cắt các khối thành mảnh | Các mảnh phụ thuộc vào trường |
| Có phải ra nước ngoài tìm chìa không? | Không, nhãn ở nhà cũng thế | Nhà phải là một trường |

![Hình 3. Từ một tấm nhãn đọc ra được những gì.](figs/04-vi.svg)

::: {.verse}
**Mỗi máy một ngăn**

| Phiếu ghi mấy nhịp, mấy lần
| Một cú gõ cửa, dần dần rộng ra
| Dọn cho đến lúc gọn nhà
| Cái sau là bội, thế là thành tên
|
| Nhãn này dán ở ngăn bên
| Máy nào cũng chỉ một tên một nhà
| Nhãn mà khác nhãn thì là
| Cửa kia chẳng mở dẫu tra chìa vàng
:::

## Cánh cửa tiếp theo

Sáu giờ, mấy vị khách cuối cùng đã về. Alice nhặt đậu. Dưới gầm bàn, cạnh chiếc va li rỗng của Oliver, cô thấy một mũi tên mà rốt cuộc cậu cũng mang về được, dù chưa hề bước lên tàu. Mũi tên này là của máy xoay $A$ trên cánh cửa sắt, hai tọa độ là $1$ và $-i$. Cứ một nhịp, cả mũi tên được nhân với $i$.

Muốn gửi trả mũi tên thì phải có hộp, muốn có hộp thì phải biết độ dài. Alice biết cách tính độ dài từ các tọa độ. Bình phương từng số, cộng lại rồi lấy căn. Cô viết bình phương thứ nhất, rồi bình phương thứ hai. Rồi cô nhìn mũi tên, nhìn bảng, rồi lại nhìn mũi tên.

Ta đã cho phép dùng những con số biết quay. Mũi tên có tọa độ là những số như thế thì dài bao nhiêu?

## Kết quả các thí nghiệm

Hãy đọc sau khi đã đoán.

### Mười bốn cú gõ

Trong bảng là số chiều của căn phòng.

| Cú gõ | Biển có $2,2,3$ | Biển có $2,2,2$ |
|---|---:|---:|
| $(1,0,0)$ | 1 | 1 |
| $(0,1,0)$ | 2 | 2 |
| $(0,0,1)$ | 1 | 1 |
| $(1,1,0)$ | 2 | 2 |
| $(1,0,1)$ | 2 | 1 |
| $(0,1,1)$ | **3** | 2 |
| $(1,1,1)$ | **3** | 2 |

Với tấm thứ nhất, bỏ qua mặt số 1 cũng được, vì cứ mỗi nhịp mặt số 2 lại chuyền sang đó một ít. Mặt số 2 và mặt số 3 thì chẳng được ai chuyền cho, nên phải gõ vào. Với tấm thứ hai, không cú gõ nào tới được ba chiều, lấy số gì cũng vậy chứ không riêng $0$ và $1$. Ở máy ấy, công thức $(x-2)^2$ biến mọi mũi tên thành $\mathbf 0$, mà bậc chỉ là $2$. Hai tấm nhãn cũng nói thế: $(x-2)^2(x-3)$ có một mục, còn $x-2,\ (x-2)^2$ có hai.

### Những hạt đậu

Ở khay lớn, đi một mạch là kín cả $12$ ô. Ở khay nhỏ, sau $4$ hạt đã về chỗ cũ, một nửa số ô vẫn trống. Bạn cũng có thể chọn bước khác, chẳng hạn lần nào cũng chỉ sang phải một ô. Trong khay nhỏ, hễ bước nào cũng như bước nào thì không thể tới quá $4$ ô. Vì sau bốn bước, ta đã đi xuống bốn lần như nhau, với $2$ hàng thì bằng không đi, và sang phải bốn lần như nhau, với $4$ cột thì cũng bằng không đi.

Đây chính là việc dọn dẹp ở mục 7.3, làm bằng đậu. Bảng có $3$ và $4$ trên đường chéo dọn xong thành $1$ và $12$: đi một mạch là đủ, và mạch ấy có $12$ bước. Bảng có $2$ và $4$ thì gọn sẵn rồi, vì $4$ chia hết cho $2$. Còn lại hai con số khác $1$, nên phải có hai kiểu bước, và mạch dài nhất có $4$ bước. Thay con số bằng đa thức thì cũng thế. Không có ước chung thì nhập được thành một mạch, có ước chung thì phải ở riêng.

### Hai con số dưới đống bừa

Ước chung lớn nhất của bốn con số là số thứ nhất. Lấy định thức, bỏ dấu đi rồi chia cho số ấy thì được số thứ hai. Trong hình, cả $8,6,22,18$ cùng chia hết cho $2$, chứ không cùng chia hết cho số nào lớn hơn. Định thức là $8\cdot18-6\cdot22=12$, và $12:2=6$. Chỉ định thức thôi thì chưa đủ, vì $1$ và $12$ cũng cho ra như vậy. Muốn thắng thì phải giấu cho kỹ cái ước chung, mà đó lại đúng là thứ không giấu được bằng những phép được phép làm.

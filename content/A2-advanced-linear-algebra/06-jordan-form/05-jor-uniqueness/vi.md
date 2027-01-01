---
title: Nhắm mắt gọi tên bộ cầu thang
form: 2
quote: "Tôi trả một xu để được xem. Rốt cuộc một ông trùm thảm kín đầu lại xem hộ tôi."
by: "Bác thợ in, viết trong sổ góp ý của buổi diễn thứ Năm"
---

Cứ thứ Năm, ngày không có thư, ông Edmund lại diễn một buổi trên gác mái. Sau tấm màn là một cỗ máy mà ông chưa nhìn thấy bao giờ. Ông ngồi trước màn, đầu trùm một tấm thảm lót cầu thang. Hôm ấy ông còn ngồi quay lưng lại nữa, vì người đưa thư chẳng tin ai và đã xoay ghế của ông đi. Chỉ có cô bé Alice được đứng sau màn. Sau mỗi nhịp máy, cô đọc to một con số, ngoài ra không nói gì khác. Cuối cùng ông Edmund phải nói được cỗ máy gồm những cầu thang nào.

"Bốn," Alice đọc, lúc máy còn chưa chạy. "Hai. Một. Không."

"Một cầu thang ba bậc và một bậc rời," ông Edmund nói với cái lò sưởi.

Màn mở ra, và ông nói đúng. Làm sao bốn con số cho ông thấy được thứ mà ông không nhìn thấy?

![Hình 1. Buổi diễn thứ Năm. Sau mỗi nhịp Alice đọc một con số, và ông Edmund chỉ có bốn con số ấy.](figs/01-vi.svg)

## Alice đếm cái gì

Alice đã đọc những con số nào? Bậc thang thì chẳng nhìn thấy bậc nào. Sau màn chỉ có một cỗ máy bốn mặt số với tấm biển

$$N=\begin{pmatrix}0&-1&0&0\\-1&0&1&0\\0&-1&0&0\\-1&-2&1&0\end{pmatrix}.$$

Lúc đầu, bốn mặt số vặn thế nào cũng được, nên cô đọc bốn. Một nhịp biến cú đẩy $(a;\ b;\ c;\ d)$ thành $(-b;\ c-a;\ -b;\ c-a-2b)$. Vẫn là bốn con số, nhưng chúng không còn tự do nữa. Đặt $p=-b$ và $q=c-a$. Khi ấy mặt thứ nhất và mặt thứ ba cùng chỉ $p$, mặt thứ hai chỉ $q$, mặt thứ tư chỉ $q+2p$. Chỉ cần đọc hai mặt đầu là tính ra được hai mặt còn lại. Vậy cô đọc hai. Cô làm tiếp như thế, lần nào cũng bắt đầu từ những con số vừa đi ra:

| Số nhịp | Các mặt số chỉ | Các số còn tự do | Cô đọc |
|---|---|---|---:|
| 0 | $(a;\ b;\ c;\ d)$ | $a;\ b;\ c;\ d$ | 4 |
| 1 | $(p;\ q;\ p;\ q+2p)$ | $p;\ q$ | 2 |
| 2 | $(-q;\ 0;\ -q;\ -2q)$ | $q$ | 1 |
| 3 | $(0;\ 0;\ 0;\ 0)$ | hết | 0 |

Con số cô đọc là số chiều của tất cả những gì còn có thể đi ra, tức là hạng của $I$, $N$, $N^2$, $N^3$. Ta viết chúng là $r_0;\ r_1;\ r_2;\ r_3$. Trong truyện 6.3, đó là số đồng xu còn lại trên một bộ cầu thang. Hồi ấy ta có cầu thang rồi mới đếm. Ông Edmund thì chỉ có kết quả đếm và phải tìm ra cầu thang.

## Đoán sớm một con số

Oliver thấy trò này dễ ợt. Vừa nghe "bốn" và "hai", cậu đã đứng lên ghế.

"Hai và hai!" cậu reo lên. "Mất hai, vậy là có hai cầu thang. Bốn bậc chia cho hai cầu thang, mỗi chiếc hai bậc!"

Nửa đầu thì đúng, và ta biết vì sao. Ở nhịp thứ nhất, mỗi cầu thang, dài hay ngắn, đều mất đúng một bậc. Mất hai bậc thì có hai cầu thang. Nhưng bốn bậc chia cho hai cầu thang ấy ra sao thì nhịp thứ nhất không cho biết. Bộ 2 và 2 sau một nhịp còn hai, bộ 3 và 1 cũng còn hai. Đến nhịp thứ hai chúng mới khác nhau: bộ trước chẳng còn gì, bộ sau còn một bậc. Vì thế ông Edmund mới đợi.

![Hình 2. Hai bộ giống nhau sau một nhịp. Đến con số thứ ba mới phân biệt được.](figs/02-vi.svg)

## Những lần tụt gọi tên cầu thang

Bây giờ đến cách làm của ông Edmund. Ông để ý đến **độ tụt**, tức là từ con số trước đến con số sau mất đi bao nhiêu. Trong buổi diễn này, các độ tụt là

$$4-2=2,\qquad2-1=1,\qquad1-0=1.$$

Một cầu thang $s$ bậc góp gì vào mỗi độ tụt? Chừng nào còn bậc thì mỗi nhịp cầu thang ấy mất một bậc. Ở nhịp thứ nhất, cầu thang nào cũng mất một. Ở nhịp thứ hai, chỉ những chiếc có ít nhất hai bậc mới còn cái để mất; ở nhịp thứ ba, chỉ những chiếc có ít nhất ba bậc. Vậy độ tụt thứ $k$ là số cầu thang có ít nhất $k$ bậc.

Có hai cầu thang có ít nhất một bậc. Có một chiếc có ít nhất hai bậc, và một chiếc có ít nhất ba bậc. Sau đó không tụt nữa. Vậy chiếc có ít nhất hai bậc thì có đúng ba bậc, còn chiếc kia có đúng một bậc. Đó là điều ông Edmund đã nói với cái lò sưởi.

Muốn biết có bao nhiêu cầu thang có *đúng* $k$ bậc thì lấy số chiếc có ít nhất $k$ bậc, trừ đi số chiếc có ít nhất $k+1$ bậc. Đó là hai độ tụt liền nhau:

$$(r_{k-1}-r_k)-(r_k-r_{k+1})=r_{k-1}-2r_k+r_{k+1}.$$

| Số bậc thang $k$ | Số cầu thang có ít nhất $k$ bậc | Số cầu thang có đúng $k$ bậc |
|---:|---:|---:|
| 1 | $4-2=2$ | $2-1=1$ |
| 2 | $2-1=1$ | $1-1=0$ |
| 3 | $1-0=1$ | $1-0=1$ |
| 4 | $0-0=0$ | $0-0=0$ |

![Hình 3. Các độ tụt vẽ thành những hàng chấm: 2; 1 và 1. Mỗi cột có một đường nét đứt bao quanh. Cột thứ nhất có ba chấm, cột thứ hai có một chấm, và đó là bộ 3 và 1.](figs/03-vi.svg)

::: {.verse}
**Buổi diễn thứ Năm**

| Thảm trùm kín cả hai tai,
| Ghế xoay ngược hướng, hỏi ai thấy gì?
| Bốn rồi hai, chẳng khó chi:
| Mất hai, hai chiếc; dài thì đợi sau.
| Một rồi lại một rơi mau,
| Thế là hết sạch: ngẩng đầu đáp ngay.
| Ba và một, mở màn này!
| Cái lò sưởi cũng vỗ tay ầm ầm.
:::

## Vì sao không thể là bộ khác

Giáo sư Abel ngồi hàng đầu, gần lò sưởi. Ông chỉ muốn biết một điều. Trong truyện trước, Alice và Oliver đã lắp bằng những vector khác nhau. Liệu có ngày một người thật khéo tay lắp được một *bộ khác* cho cùng cỗ máy ấy không?

Không ai làm được. Những gì có thể đi ra khỏi máy sau $k$ nhịp họp thành một không gian, và tính trong cơ sở nào thì số chiều của không gian ấy cũng thế. Vậy các con số Alice đọc là của cỗ máy. Giả sử có hai người thợ mang đến hai bộ cầu thang cho cỗ máy sau màn. Bộ nào cũng phải mất bậc đúng như cỗ máy, nên cả hai đều cho dãy số 4; 2; 1; 0. Bây giờ nhìn lại bảng ở trên. Bảng ấy lấy dãy số mà tính ra số cầu thang của từng độ dài, và chẳng có chỗ nào hỏi ai là người lắp. Với cả hai người thợ, bảng cùng trả lời "một chiếc ba bậc và một bậc rời", vậy hai bộ là một. Đó là **tính duy nhất của dạng chuẩn Jordan**. Các bậc thì có nhiều cách chọn. Bộ cầu thang thì không, chỉ có thể đổi thứ tự đứng cạnh nhau.

## Khi không phải thứ gì cũng rơi

"Cái máy này hợp với ông quá rồi," người đưa thư nói. "Thứ gì cũng rơi hết. Gặp máy thật thì sao?"

Cỗ máy lớn nhất của Xưởng Tối đứng dưới đáy, có tám mặt số, tên là Số Tám. Mỗi nhịp của máy là một lần dùng một tấm biển tám hàng tám cột, và không ai vẽ máy ra được. Alice đi thang máy xuống, rồi đọc vọng lên qua giếng thang: tám, sáu, năm, bốn, bốn.

Từ đó trở đi chẳng có gì đổi nữa. Các độ tụt là $2;\ 1;\ 1;\ 0$. Vậy ứng với số $0$ có hai cầu thang, một chiếc ba bậc và một bậc rời. Có bốn chiều cuối cùng về vector 0. Bốn chiều kia sau nhịp nào cũng vẫn còn, nên không thể đang rơi trên một cầu thang như thế.

![Hình 4. Những con số đọc cho Số Tám. Bốn chiều ở dưới không bao giờ mất và không làm thay đổi độ tụt. Phần phía trên mất lần lượt 2; 1 và 1.](figs/04-vi.svg)

Bốn chiều ấy làm gì? Về chuyện đó, các con số chẳng cho biết gì, ngoài việc trên bốn chiều ấy $0$ không phải là trị riêng. Nhưng điều này lại giúp được ta. Lấy một cỗ máy $T$ có nhiều trị riêng, và hỏi về các cầu thang của một trị riêng $\lambda$. Hãy bớt phần kéo giãn $\lambda$ đi, rồi đọc hạng của các lũy thừa của $T-\lambda I$. Trên dạng chuẩn Jordan, mọi số trên đường chéo chính đều bớt đi $\lambda$. Các cầu thang của $\lambda$ bây giờ có số $0$ ở đó, và chúng rơi. Một cầu thang của số $\mu$ khác thì có $\mu-\lambda$, và số này khác $0$. ($\mu$ là chữ Hy Lạp, đọc là muy.) Khối như thế có toàn số 0 phía dưới đường chéo chính và không có số 0 nào trên đường chéo, nên định thức của khối, bằng tích các số trên đường chéo, khác $0$ (quyển A1, Chương 7), và khối chẳng mất gì. Lần đọc nào các cầu thang của $\mu$ cũng góp cùng một số, và trong các độ tụt chúng triệt tiêu. Vậy ta có thể đi từ trị riêng này sang trị riêng khác, đếm riêng cho từng số.

![Hình 5. Cỗ máy của truyện 6.2 có một cầu thang hai bậc ứng với số 2 (xanh) và một bậc rời ứng với số 3 (cam). Bớt 2 rồi cho máy chạy: phần xanh rơi về 0, phần cam vẫn còn.](figs/05-vi.svg)

## Hai tấm biển, một cỗ máy?

Hết buổi diễn, bác thợ in đặt lên sân khấu hai tấm biển và hỏi có phải cùng một món hàng không:

$$A=\begin{pmatrix}1&1&0\\0&1&0\\0&0&1\end{pmatrix},\qquad B=\begin{pmatrix}1&0&1\\0&1&0\\0&0&1\end{pmatrix}$$

Hai tấm biển gọi là **đồng dạng** nếu chúng là của cùng một cỗ máy, viết trong hai cơ sở. Với vốn liếng từ quyển A1, nhiều khi ta trả lời được là không, chẳng hạn khi hai định thức khác nhau. Còn muốn trả lời là có thì phải tìm ra hai cơ sở. Bây giờ chỉ cần đếm. Cả hai chỉ có một trị riêng là $1$. $A-I$ biến $(x;\ y;\ z)$ thành $(y;\ 0;\ 0)$, còn $B-I$ biến thành $(z;\ 0;\ 0)$. Bên nào cũng còn một số tự do, và nhịp sau thì mọi thứ về $0$. Cả hai đều cho ba con số $3;\ 1;\ 0$, độ tụt $2;\ 1$, tức là cầu thang 2 và 1. Vậy chúng có cùng dạng chuẩn Jordan, và chúng đồng dạng.

Quy tắc ấy đúng cho mọi tấm biển có đa thức đặc trưng tách được trên trường đang xét: hai tấm biển đồng dạng khi và chỉ khi chúng có cùng đa thức đặc trưng và cùng dãy hạng với từng trị riêng. Chỉ so đa thức đặc trưng và đa thức tối tiểu thì *không* đủ. Bộ 2 và 2 với bộ 2; 1 và 1 đều có bốn bậc và cầu thang dài nhất hai bậc, nên cả hai đều cho $t^4$ và $t^2$. Nhưng khi đọc hạng thì một bên là $4;\ 2;\ 0$, bên kia là $4;\ 1;\ 0$.

Ông Edmund gỡ tấm thảm khỏi đầu và cúi chào cái lò sưởi.

## Con đường đã đi

![Hình 6. Con đường đã đi.](figs/06-vi.svg)

Cả buổi diễn dựa vào một điều: Alice phải biết con số trên mặt số còn tự do hay bằng $0$. Với các số nguyên thì cô biết. Nhưng đến thứ Sáu, chiếc cân đi sửa được mang về, và lần đầu tiên hai lần cân của ông Edmund không khớp nhau. Một lần cân được $0{,}0000$, lần kia được $0{,}0001$. Một chút xíu như thế thì làm gì được một cầu thang?

## Bí mật toán học

> **Dãy hạng.** Cho $T$ là ánh xạ tuyến tính từ $V$ vào chính $V$, trong đó $V$ có số chiều hữu hạn là $n$, và $\lambda$ là một số của trường. Viết $r_k=\operatorname{rank}(T-\lambda I)^k$, với $r_0=n$.
>
> **Độ tụt.** Nếu $T$ có dạng chuẩn Jordan thì $r_{k-1}-r_k$ là số khối ứng với $\lambda$ có cỡ ít nhất $k$. Số khối có cỡ đúng bằng $k$ là $r_{k-1}-2r_k+r_{k+1}$.
>
> **Tính duy nhất.** Vì thế dạng chuẩn Jordan của $T$ là duy nhất, nếu không kể thứ tự các khối.
>
> **Phép thử.** Cho $A$ và $B$ là hai ma trận vuông cùng cỡ có đa thức đặc trưng tách được trên $F$. Chúng đồng dạng trên $F$ khi và chỉ khi hai đa thức đặc trưng bằng nhau và $\operatorname{rank}(A-\lambda I)^k=\operatorname{rank}(B-\lambda I)^k$ với mọi trị riêng $\lambda$ và mọi $k\geq1$.

Hạng là số chiều của tất cả những gì có thể đi ra. Không phải đếm mãi: hễ hai hạng liền nhau bằng nhau thì mọi hạng về sau cũng bằng chúng. $A$ và $B$ đồng dạng nếu có một ma trận khả nghịch $S$ với $B=S^{-1}AS$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Dãy hạng $r_0,r_1,r_2,\ldots$ | Sau mỗi nhịp, một con số đọc từ sau màn | Tả được bộ cầu thang mà không cần cho xem |
| Độ tụt thứ $k$ | Một hàng chấm, mỗi cầu thang đủ dài góp một chấm | Đổi hạng thành độ dài |
| Các số khác triệt tiêu | Bốn chiều không bao giờ mất | Xét riêng được từng trị riêng |
| Hai tấm biển đồng dạng | Một món hàng, hai cách gói | Dãy hạng quyết định, không cần tìm cơ sở |

## Thử nghĩ xem

1. Một máy lũy linh sáu mặt số có dãy hạng $6;\ 3;\ 1;\ 0$. Hãy gọi tên các cầu thang.
2. Một tấm biển cỡ 7 có dãy hạng $7;\ 4;\ 3;\ 2;\ 2$ với số $1$ và $7;\ 6;\ 5;\ 5$ với số $-3$. Dạng chuẩn Jordan là gì?
3. Có người đọc dãy $5;\ 3;\ 0$ cho một máy lũy linh năm mặt số. Vì sao chắc chắn người ấy đã đếm sai?

::: {.answers}
**Lời giải.**

1. Các độ tụt là $3;\ 2;\ 1$. Có ba cầu thang, hai chiếc có ít nhất hai bậc, một chiếc có ít nhất ba bậc. Vậy đó là bộ 3; 2 và 1.
2. Với số $1$, các độ tụt là $3;\ 1;\ 1;\ 0$, nên có các cầu thang 3; 1 và 1. Với số $-3$, các độ tụt là $1;\ 1;\ 0$, nên có một cầu thang hai bậc. Dạng chuẩn gồm các khối $J_3(1)$, $J_1(1)$, $J_1(1)$ và $J_2(-3)$, và $3+1+1+2=7$.
3. Khi ấy các độ tụt là $2;\ 3$. Như thế có tất cả hai cầu thang, mà lại có ba chiếc có ít nhất hai bậc. Độ tụt không bao giờ tăng lên.
:::

## Ghi chú lịch sử

**Người đếm hạng.** Eduard Weyr sinh năm 1852 ở Praha. Năm 1885, ông đăng trên tạp chí Comptes Rendus ở Paris một bài ngắn về cách chia các ma trận thành từng loại, và năm 1890 có thêm một bài dài hơn. Dạng chuẩn của ông dựng từ các độ tụt, còn dạng chuẩn của Jordan dựng từ độ dài các cầu thang. Với những dấu chấm ở Hình 3 thì Weyr đọc theo hàng, Jordan đọc theo cột. Bên cạnh dạng chuẩn Jordan, dạng của Weyr ít ai biết đến: một cuốn cẩm nang đại số tuyến tính dày 1400 trang in năm 2007 không nhắc tới. Về phần mình, Weyr cũng chưa bao giờ nhắc đến Jordan. Ngày nay, dạng chuẩn của ông có ích khi nghiên cứu các ma trận giao hoán với nhau.

*Nguồn: "Eduard Weyr", MacTutor, Đại học St Andrews.*

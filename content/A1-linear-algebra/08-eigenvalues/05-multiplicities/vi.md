---
title: Hai thùng hàng một nhãn
form: 2
---

Chuyến tàu trưa chở đến hai thùng hàng cùng một nhãn, nặng bằng nhau, đóng số đinh cũng bằng nhau. Một thùng gửi cho bác thợ bánh, bác đặt cỗ máy làm mọi thứ to gấp đôi. Thùng kia gửi cho ông thợ may, ông đặt cỗ máy vừa làm to ra vừa kéo xiên đi, để cắt tay áo. Ở xứ ấy, nhãn dán trên thùng không nói cỗ máy dùng làm gì. Nó ghi phương trình đặc trưng, phương trình có nghiệm là các trị riêng. Cả hai nhãn đều ghi

$$(\lambda-2)^2=0$$

Ông trưởng ga ngó thùng này rồi ngó thùng kia, và phán rằng nhãn nào cũng là nhãn, ai đến trước thì lấy thùng bên trái. Oliver tán thành: hai cỗ máy có cùng phương trình thì phải là hai cỗ máy như nhau. Đinh lại đóng rất chắc, chẳng ai muốn nhổ. Làm sao Alice biết được họ nói đúng hay sai?

![Hình 1. Hai thùng hàng trên sân ga. Phương trình trên hai nhãn giống hệt nhau.](figs/01-vi.svg)

## Một cái khe và hai mũi tên

Thùng nào cũng có một cái khe để bỏ thư, hay trong trường hợp này là bỏ mũi tên. Oliver bỏ $(1;0)$ vào cả hai, và cả hai đều trả ra $(2;0)$. Cậu thấy thế là đủ. Alice bỏ tiếp $(0;1)$. Thùng bên trái trả ra $(0;2)$. Thùng bên phải trả ra $(1;2)$, một mũi tên ngả sang bên như người nghiêng mình ngó qua góc tường. Muốn biết một cỗ máy hai hàng thì hai mũi tên ấy là đủ, vì hai câu trả lời chính là hai cột của nó:

$$B=\begin{pmatrix}2&0\\0&2\end{pmatrix},\qquad T=\begin{pmatrix}2&1\\0&2\end{pmatrix}$$

| Câu hỏi | Máy của bác thợ bánh $B$ | Máy của ông thợ may $T$ |
|---|---|---|
| Phương trình | $(\lambda-2)^2=0$ | $(\lambda-2)^2=0$ |
| Tổng đường chéo chính (vết) | 4 | 4 |
| Định thức | 4 | 4 |
| Đưa (1; 0) đến đâu | (2; 0) | (2; 0) |
| Đưa (0; 1) đến đâu | (0; 2) | (1; 2) |
| Mũi tên nào giữ nguyên đường thẳng của mình | mọi mũi tên | chỉ những mũi tên dọc theo (1; 0) |

Vậy cái nhãn không nói hết mọi chuyện. Nó cho biết cỗ máy có những con số nào. Nó không cho biết có bao nhiêu mũi tên đi cùng mỗi con số.

![Hình 2. Mười sáu mũi tên đi vào, màu xanh, và đi ra, màu cam. Máy của bác thợ bánh không làm mũi tên nào lệch hướng. Máy của ông thợ may làm lệch tất cả, trừ hai mũi tên nằm ngang.](figs/02-vi.svg)

## Ghế và khách

Nhưng chỉ có một hướng đi cùng số $2$, sao trên nhãn nó lại xuất hiện hai lần? Hãy hình dung phương trình là người dọn bàn. Thừa số $(\lambda-2)$ xuất hiện hai lần, nên ở bàn Số Hai người ta kê hai cái ghế. Số ghế gọi là **bội đại số** của trị riêng. Rồi khách đến. Khách là các vector riêng, nhưng những bội của cùng một mũi tên chỉ tính là một người, vì họ khoác tay nhau đi trên cùng một đường thẳng. Vậy ta đếm số hướng độc lập với nhau. Con số ấy, cũng là số chiều của không gian riêng, gọi là **bội hình học**.

Máy của bác thợ bánh có hai ghế và hai khách. Máy của ông thợ may có hai ghế mà chỉ có một khách.

![Hình 3. Nhãn quyết định số ghế. Còn bao nhiêu ghế có người ngồi thì phải hỏi chính cỗ máy.](figs/03-vi.svg)

::: {.verse}
**Bữa tối ở bàn Số Hai**

| Nhãn ghi hai người ăn,
| Ta bày hai bộ đĩa,
| Hai ghế, hai cái khăn,
| Một nồi canh, hai thìa.
|
| Tám giờ, Một-Không đến,
| Chào, ngồi, xin lát bánh.
| Ta chờ tàn cây nến,
| Nồi canh đã nguội lạnh.
|
| "Còn ai nữa đâu nào?"
| Nàng bảo, và cười khẽ.
| Ghế bên chẳng ai vào,
| Chiếc khăn nằm lặng lẽ.
:::

Bữa tối này có hai quy tắc. Quy tắc thứ nhất: bàn nào cũng có ít nhất một khách. Sở dĩ có cái bàn ấy là vì $\det(A-\lambda I)=0$, mà cỗ máy có định thức bằng $0$ thì thế nào cũng đưa một mũi tên khác vector $\mathbf 0$ về vector $\mathbf 0$. Mũi tên đó chính là khách.

Quy tắc thứ hai: khách không bao giờ nhiều hơn ghế. Giả sử có hai vị khách độc lập với nhau đến bàn Số Hai. Ta mô tả mọi mũi tên bằng những bước theo hai vị ấy, và nếu không gian còn chiều nào nữa thì thêm những bước theo vài hướng khác. Nhìn như vậy, trên hai hướng đầu cỗ máy chỉ biết nhân đôi, nên đường chéo chính của nó bắt đầu bằng $2$ và $2$, bên dưới toàn số $0$. Thế thì thừa số $(\lambda-2)$ có mặt trong phương trình ít nhất hai lần, vì thay cách mô tả không làm thay đổi định thức (xem mục 7.6), nên cũng không làm thay đổi phương trình. Nói gọn lại, khách nào đến cũng mang theo ghế của mình:

$$1\le\text{bội hình học}\le\text{bội đại số}$$

## Khi ghế nào cũng có người

Giờ ta nói được khi nào một cỗ máy **chéo hóa được**, nghĩa là có đủ vector riêng để tách mọi mũi tên ra thành từng phần. Cỗ máy $n$ hàng cần $n$ vector riêng độc lập tuyến tính. Nếu phương trình của nó chỉ có nghiệm thực thì cái nhãn kê ra tất cả $n$ ghế. Khách ở những bàn khác nhau thì luôn độc lập với nhau. Vậy cỗ máy chéo hóa được khi và chỉ khi ghế nào cũng có người ngồi. Còn một ghế trống thì nó **không chéo hóa được**. Tiếng Anh gọi cỗ máy như thế là "defective", nghĩa là thiếu, nhưng nó chỉ thiếu khách chứ không hỏng hóc gì.

| Cỗ máy | Bàn số | Ghế | Khách | Chéo hóa được? |
|---|---:|---:|---:|---|
| $\begin{pmatrix}2&1\\1&2\end{pmatrix}$ | 3 | 1 | 1 | được |
| | 1 | 1 | 1 | |
| $\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}$ | 1 | 2 | 2 | được |
| | 4 | 1 | 1 | |
| $\begin{pmatrix}3&1&0\\0&3&0\\0&0&3\end{pmatrix}$ | 3 | 3 | 2 | không |
| $\begin{pmatrix}3&1&0\\0&3&1\\0&0&3\end{pmatrix}$ | 3 | 3 | 1 | không |

Bàn một ghế thì chẳng bao giờ sinh chuyện, vì ít nhất một khách sẽ đến mà nhiều nhất cũng chỉ một khách ngồi được. Bởi vậy cỗ máy có $n$ trị riêng khác nhau thì luôn ổn. Bàn nhiều ghế thì vẫn có thể đủ khách, như cỗ máy thứ hai trong bảng. Phải nhìn mới biết.

Mà phải nhìn cho kỹ, vì không phải lúc nào ghế trống cũng dễ thấy như ở máy của ông thợ may. Đây là một cỗ máy không có số $0$ nào, cũng chẳng có số $2$ nào:

$$H=\begin{pmatrix}3&1\\-1&1\end{pmatrix}$$

Vết của nó là $4$, định thức là $3\cdot1-1\cdot(-1)=4$, nên nhãn vẫn là $(\lambda-2)^2=0$. Bớt $2$ ở mỗi số trên đường chéo chính. Hàng đầu nói $x+y=0$, hàng sau nói $-x-y=0$, cũng thế thôi, và chỉ có một khách là $(1;-1)$. Lúc nào cũng đếm khách theo một cách: giải hệ $(A-\lambda I)\mathbf v=\mathbf 0$ rồi đếm số hướng tự do.

## Người khách thứ hai ở đâu

Alice không ưa cái ghế trống. Cô sửa một con số trong máy của ông thợ may, chỉ sửa một chút, và gọi chút ấy là $\varepsilon$, chữ cái người ta hay dùng cho những thứ nhỏ xíu:

$$\begin{pmatrix}2&1\\0&2+\varepsilon\end{pmatrix}$$

Bây giờ có hai số khác nhau là $2$ và $2+\varepsilon$, và có hai khách là $(1;0)$ và $(1;\varepsilon)$. Có thể thử lại người khách thứ hai: cỗ máy đưa mũi tên ấy đến $(2+\varepsilon;\ 2\varepsilon+\varepsilon^2)$, đúng bằng $2+\varepsilon$ lần mũi tên cũ. Khi $\varepsilon$ nhỏ dần, mũi tên thứ hai hạ xuống sát mũi tên thứ nhất như lưỡi kéo khép lại, và khi $\varepsilon$ bằng $0$ thì hai mũi tên thành một.

![Hình 4. Vector riêng thứ hai khi ε = 1, khi ε = 0,5, khi ε = 0,1, và cuối cùng khi ε = 0.](figs/04-vi.svg)

Ai phải tính với số đo thì nên nhớ chuyện này. Một sai số tí hon cũng làm lưỡi kéo hé ra, thành thử trên giấy cỗ máy trông có vẻ hiền lành. Nhưng dùng hai mũi tên gần như trùng nhau để tách một mũi tên khác thì khổ lắm. Các phần tách ra lớn khủng khiếp, và gần như triệt tiêu nhau.

## Dấu vết của chiếc ghế trống

Liệu ta vẫn biết được sau một trăm lần qua máy thì ra gì chăng? Với máy của bác thợ bánh thì dễ, vì $B^k$ nhân mọi thứ với $2^k$. Alice cho $(0;1)$ qua máy của ông thợ may mấy lần liền và ghi lại.

| Số lần qua máy $k$ | Số thứ nhất | Số thứ hai | Số thứ nhất chia số thứ hai |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 0 |
| 1 | 1 | 2 | 0,5 |
| 2 | 4 | 4 | 1 |
| 3 | 12 | 8 | 1,5 |
| 4 | 32 | 16 | 2 |
| 5 | 80 | 32 | 2,5 |

Số thứ hai cứ gấp đôi, đúng như mong đợi. Số thứ nhất cũng gấp đôi, nhưng mỗi lần lại được số thứ hai cho thêm quà. Sau $k$ lần nó đã nhận $k$ món. Món nhận sớm thì nhỏ nhưng được gấp đôi nhiều lần. Món nhận muộn thì lớn nhưng ít được gấp đôi. Vì vậy cuối cùng món nào cũng bằng nhau, bằng $2^{k-1}$. Chẳng hạn sau 3 lần, số thứ nhất đã nhận $1$, $2$ và $4$, đến lúc này đều thành $4$, cộng lại là $12$. Nói chung:

$$T^k=\begin{pmatrix}2^k&k\,2^{k-1}\\0&2^k\end{pmatrix}$$

Vậy là có thêm một thừa số mới, thừa số $k$. Thấy nó là biết có ghế trống. Mũi tên ngả dần về phía vị khách duy nhất, nhưng ngả chậm, vì mỗi lần qua máy thương số ở cột cuối chỉ tăng $0{,}5$.

![Hình 5. Hướng của mũi tên (0; 1) sau 0 đến 8 lần qua máy của ông thợ may. Nó tiến gần đường thẳng của (1; 0), mỗi bước lại ngắn hơn bước trước.](figs/05-vi.svg)

$T$ cũng chẳng phải trường hợp kỳ quặc cá biệt. Nhìn theo $(1;-1)$ và $(1;0)$ thì cỗ máy $H$ ban nãy chính là $T$. Nói chung, cỗ máy nào có toàn trị riêng thực cũng mô tả lại được sao cho các trị riêng nằm trên đường chéo chính, ngoài ra toàn số $0$, chỉ trừ vài số $1$ nằm sát phía trên đường chéo chính, cứ mỗi ghế trống một số. Đó gọi là **dạng Jordan**. Chứng minh thì để dành cho một cuốn sách sau, còn tên thì cứ biết từ bây giờ.

## Cánh cửa đóng êm

Phía trên nhiều cánh cửa có gắn một cỗ máy thiếu khách như thế. Bộ đóng cửa tự động gồm một lò xo và một cái hãm. Lò xo kéo cửa về phía khung, cái hãm thì chống lại tốc độ. Ta ghi vị trí và tốc độ của cánh cửa thành một cặp số. Với một mức hãm nhất định và với đơn vị đo chọn cho tiện, cỗ máy cho biết cặp số ấy thay đổi nhanh chậm ra sao là

$$\begin{pmatrix}0&1\\-1&-2\end{pmatrix},\qquad(\lambda+1)^2=0$$

Ở số $-1$ có hai ghế và một khách là $(1;-1)$. Mở cửa ra một khoảng bằng $1$ rồi buông tay, sau thời gian $t$ cửa còn mở $(1+t)e^{-t}$. Phần $e^{-t}$, cứ mỗi giây lại nhỏ đi cùng một số lần, là do số $-1$, còn chữ $t$ đứng cạnh là món quà của chiếc ghế trống. Chương 9 sẽ kể cách tìm ra những công thức như vậy.

![Hình 6. Ba cánh cửa cùng được mở ra một khoảng bằng 1 rồi buông tay. Hãm yếu thì cửa đu qua đu lại, hãm mạnh thì cửa bò rất lâu, ở giữa là mức hãm có chiếc ghế trống.](figs/06-vi.svg)

Hãm yếu hơn thì cửa đu qua khung rồi đu về. Hãm mạnh hơn thì cửa bò mãi mới tới. Trị riêng kép nằm đúng ở ranh giới, nơi cánh cửa đóng nhanh hết mức mà không đu. Kỹ sư nhắm vào ranh giới ấy khi làm cửa, làm cân, làm bộ giảm xóc cho ô tô.

## Con đường đã đi

![Hình 7. Cách biết một bàn đã đủ khách hay chưa.](figs/07-vi.svg)

Bác thợ bánh nhận thùng bên trái, ông thợ may nhận thùng bên phải, và ai cũng hài lòng. Ông trưởng ga chép mấy câu vào mặt sau tờ vận đơn:

::: {.verse}
**Cái nhãn nói gì**

| Nhãn ghi số ghế mà thôi,
|     Còn bao nhiêu khách đến ngồi, không ghi.
| Muốn tường, trừ số ấy đi,
|     Giải ra mấy hướng, đếm thì biết ngay.
| Ít ra một khách tới đây,
|     Nhiều thì vừa đủ ghế này, không hơn.
| Đủ người, chéo hóa gọn trơn,
|     Thiếu người, có chữ $k$ vờn quanh ta.
:::

Vậy là hai cỗ máy có thể cùng phương trình mà vẫn khác nhau, và cái phân biệt chúng là số khách. Trong lúc mọi người khuân thùng, con mèo Euclid chui qua một cái cổng tròn phía sau nhà ga. Nhãn trên cổng ghi $\lambda^2+1=0$. Không số thực nào thỏa mãn phương trình đó. Lẽ nào có cái bàn không một ai ngồi?

## Bí mật toán học

> Cho $\lambda$ là một trị riêng của ma trận $A$ cỡ $n\times n$.
>
> **Bội đại số:** số lần $\lambda$ là nghiệm của $p_A(\lambda)=\det(\lambda I-A)$.
>
> **Bội hình học:** $\dim E_\lambda$, tức là số vector riêng độc lập tuyến tính ứng với trị riêng này. Nó bằng $n$ trừ đi hạng của $A-\lambda I$.
>
> **Luôn luôn:** $1\le$ bội hình học $\le$ bội đại số.
>
> **Chéo hóa được:** nếu cả $n$ nghiệm của $p_A$, tính cả bội, đều là số thực thì $A$ chéo hóa được khi và chỉ khi hai bội bằng nhau với mọi trị riêng. Chỉ cần một trị riêng có hai bội khác nhau là $A$ **không chéo hóa được**.

Bội đại số đọc ra từ đa thức, bội hình học có được nhờ giải một hệ phương trình. Hạng là số phương trình thật sự nói thêm điều mới trong hệ ấy, nên $n$ trừ đi hạng chính là số hướng tự do.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cùng đa thức, khác cỗ máy | Hai thùng hàng một nhãn | Đừng chỉ tin vào trị riêng |
| Bội đại số | Ghế quanh bàn | Đếm nghiệm |
| Bội hình học | Khách đến ăn | Đếm hướng |
| Ít nhất là 1, nhiều nhất là bội đại số | Một khách chắc chắn đến, ai cũng có ghế | Chỉ phải xem những bàn nhiều ghế |
| Chéo hóa được | Ghế nào cũng có người | Biết có tách được mọi mũi tên không |
| Hai vector riêng thành một | Lưỡi kéo khép lại | Cẩn thận với những số gần bằng nhau |
| Thừa số $k$, dạng Jordan | Mỗi lần qua máy một món quà | Tính lũy thừa khi không chéo hóa được |

## Thử nghĩ xem

1. Một ma trận có $5$ hàng, một trị riêng của nó có bội đại số là $2$. Bội hình học của trị riêng ấy có thể là bao nhiêu?
2. Với những số $b$ nào thì $\begin{pmatrix}1&b\\0&4\end{pmatrix}$ chéo hóa được? Còn $\begin{pmatrix}4&b\\0&4\end{pmatrix}$ thì sao?
3. Một ma trận hai hàng chéo hóa được, và nhãn của nó là $(\lambda-2)^2=0$. Trong thùng là cỗ máy nào?

::: {.answers}
**Lời giải.** 1. Là $1$ hoặc $2$. Số hàng của ma trận không ảnh hưởng gì. 2. Ma trận đầu thì với mọi $b$, vì $1$ và $4$ khác nhau. Ma trận sau thì chỉ khi $b=0$, còn không thì có hai ghế mà chỉ một khách. 3. Chỉ có thể là máy của bác thợ bánh. Bàn Số Hai có hai khách độc lập, nên mũi tên nào cũng ghép từ những phần được nhân đôi, vì thế mũi tên nào cũng được nhân đôi.
:::

## Ghi chú lịch sử

**Ba ông cùng tên Jordan.** Camille Jordan (1838 đến 1922) là một kỹ sư người Pháp, vừa làm việc vừa nghiên cứu toán. Bộ khảo luận về đại số của ông ra đời năm 1870, trong đó có định lý về dạng ma trận mang tên ông. Ở đấy ông không nói về những con số quen thuộc mà về một kho số hữu hạn, đếm hết vòng thì quay lại từ đầu như trên mặt đồng hồ. Có vẻ ông không biết rằng Karl Weierstrass đã tìm ra những kết quả cùng loại trước mình. Ông Jordan trong phép khử Gauss-Jordan là người khác, tên là Wilhelm, dùng phép khử vào việc đo đất. Còn ông Jordan trong đại số Jordan là người thứ ba, nhà vật lý Pascual. Rắc rối y như trên sân ga, một cái nhãn dán cho mấy thùng hàng.

*Nguồn: MacTutor, "Marie Ennemond Camille Jordan".*

---
title: Căn phòng tả từ bên ngoài
form: 2
quote: "Cho thuê phòng. Không cửa ra vào, không cửa sổ, chiều cao không đáng kể. Không xem phòng được, nhưng có danh sách."
by: "Bảng tin cạnh thang máy"
---

Mấy tuần nay Oliver tìm một căn phòng rẻ để chứa bộ sưu tập vỏ chai, và cậu tìm được ngay trong Xưởng Tối. Giá cả thật dễ chịu. Giáo sư đi cùng cậu đến xem. Vách trong cùng của gian hầm cuối là đá trần. Ở góc trái của vách, sát mặt sàn, có cái lỗ to bằng thân bút chì. Căn phòng chính là cái lỗ ấy. Đó là một đường hầm chạy thẳng trong lòng đá: cứ sang phải một mét thì lại vào sâu một mét và lên cao một mét. Từ góc vách, đường hầm còn đi tiếp theo chiều ngược lại, chúi xuống dưới sàn. Không ai biết nó dừng ở đâu.

Oliver thò ngón tay vào xem trong ấy có khô không. Khô thật. Có điều cậu không rút ngón tay ra được nữa. Trong lúc giáo sư đi tìm xà phòng, Alice hỏi bác ghi số xem đã có ai nhìn thấy bên trong căn phòng này chưa.

"Chưa ai cả," bác đáp và mở sổ ra đúng trang toàn số 0. "Người ta đi vòng ngoài mà treo đồng hồ. Chiếc nào chỉ 0 ở khắp căn phòng thì được vào danh sách."

Thế mà đủ sao? Một danh sách toàn số 0 thì tả căn phòng kiểu gì?

## Những đồng hồ chỉ số 0

Ta đo từ góc vách. Mỗi điểm trong lòng đá có ba con số: $x$ mét sang phải, $y$ mét vào sâu, $z$ mét lên cao. Mọi điểm họp lại thành không gian $\mathbb{R}^3$. Đường hầm gồm mọi bội của $(1;\ 1;\ 1)$, kể cả bội âm. Vậy đường hầm là một không gian con, một đường thẳng đi qua gốc tọa độ.

![Hình 1. Đường hầm đi qua góc vách và chạy theo hướng (1; 1; 1). Mỗi bước là một mét sang phải, một mét vào sâu và một mét lên cao.](figs/01-vi.svg)

Có thể buộc một viên bi nhỏ vào sợi dây mảnh rồi cho nó chạy trong đường hầm. Các đồng hồ trên tường theo dõi viên bi, và mỗi chiếc chỉ ra một con số cho vị trí của nó, chẳng hạn $x-y$ hay $x+y$.

| Đồng hồ | Bi ở $(1;\ 1;\ 1)$ | Bi ở $(2;\ 2;\ 2)$ | Vào danh sách? |
|---|---:|---:|---|
| $x-y$ | 0 | 0 | có |
| $y-z$ | 0 | 0 | có |
| $3x-y-2z$ | 0 | 0 | có |
| $x+y$ | 2 | 4 | không |

Thử một đồng hồ thì chỉ cần một điểm. Nếu nó chỉ 0 ở $(1;\ 1;\ 1)$ thì ở mọi bội cũng chỉ 0. Ở đó đồng hồ $ax+by+cz$ chỉ $a+b+c$. Vậy nó vào danh sách khi và chỉ khi

$$a+b+c=0$$

![Hình 2. Viên bi ở (1; 1; 1). Ba chiếc kim nằm yên ở số 0, một chiếc thì không.](figs/02-vi.svg)

Danh sách này dài vô tận, vì có vô số hàng $(a\ \ b\ \ c)$ như thế. Nhưng nó không lộn xộn. Hai đồng hồ cùng chỉ 0 trong phòng thì tổng của chúng cũng chỉ 0, và mọi bội cũng vậy. Thế nên bản thân danh sách là một không gian, một không gian con của không gian đối ngẫu. Người ta gọi nó là **linh hóa tử** của căn phòng. "Linh" ở đây là số không, "hóa" là biến thành, còn "tử" là cái làm việc ấy, như trong "toán tử": những đồng hồ này biến mọi điểm trong phòng thành số 0. Với không gian con $W$, người ta viết $W^0$.

Danh sách ấy lớn đến đâu? Chỉ hai đồng hồ là đủ làm ra tất cả. Từ $a+b+c=0$ ta có $c=-a-b$, và khi đó

$$ax+by+cz=a\,(x-y)+(a+b)\,(y-z)$$

Với $3x-y-2z$ thì được $3(x-y)+2(y-z)$. Mà cũng không bỏ bớt được chiếc nào. Giả sử $p\,(x-y)+q\,(y-z)$ cho số 0 ở khắp nơi. Ở $(1;\ 0;\ 0)$ số chỉ là $p$, ở $(0;\ 0;\ 1)$ số chỉ là $-q$, nên $p$ và $q$ đều bằng 0. Hai đồng hồ ấy độc lập tuyến tính, và danh sách có số chiều 2. Căn phòng có số chiều 1.

## Phòng nhỏ, danh sách dài

"Phòng càng to thì danh sách phải càng dài chứ," Oliver nói. Ngón tay cậu vẫn kẹt trong lỗ, xà phòng lên đến khuỷu. Rao vặt nào mà chẳng thế: căn hộ càng nhiều phòng thì lời tả càng dài.

Hai bạn thử nghĩ đến những căn phòng khác trong cùng khối đá. Phòng nhỏ nhất chỉ là cái góc, $\{0\}$. Đồng hồ nào cũng chỉ 0 ở đó, nên danh sách của nó có *mọi* đồng hồ. Mặt phẳng $x=y$ đứng thẳng và chia khối đá làm đôi. Danh sách của nó chỉ có $x-y$ và các bội. Còn nếu phòng là cả khối đá thì trong danh sách chỉ còn chiếc đồng hồ bị đóng đinh.

| Căn phòng $W$ | Số chiều của $W$ | Số chiều của $W^0$ | Cộng lại |
|---|---:|---:|---:|
| cái góc | 0 | 3 | 3 |
| đường hầm | 1 | 2 | 3 |
| mặt phẳng $x=y$ | 2 | 1 | 3 |
| cả khối đá | 3 | 0 | 3 |

Hóa ra ngược hẳn. Phòng lớn thì có nhiều điểm, mà đồng hồ phải lặng im ở từng điểm một. Chẳng mấy chiếc làm nổi.

![Hình 3. Số chiều của phòng và của danh sách. Cộng lại lúc nào cũng là 3.](figs/03-vi.svg)

Tại sao tổng luôn như nhau? Hãy lấy những thanh nối, tức là một cơ sở, bắt đầu từ căn phòng. Với đường hầm, đó là $(1;\ 1;\ 1)$, rồi ta thêm $(0;\ 1;\ 1)$ và $(0;\ 0;\ 1)$. Cơ sở đối ngẫu là $x$, $y-x$ và $z-y$. Mỗi đồng hồ là một tổ hợp của ba chiếc này, với các hệ số là số chỉ của nó trên ba thanh. Đồng hồ có tên trong danh sách thì chỉ 0 với thanh đầu tiên. Vậy hệ số đầu bằng 0, và chỉ hai chiếc kia được dùng. Nói chung, phòng chiếm $k$ trong $n$ thanh, còn danh sách được $n-k$ đồng hồ của các thanh khác:

$$\dim W+\dim W^0=\dim V$$

::: {.verse}
**Cho thuê**

| Tủ con tả kín mười trang:
| Không cao, không rộng, không sang, không dài.
| Cung vua thì chẳng nói dai,
| Một dòng là đủ, còn ai chê nghèo?
:::

## Từ danh sách trở về căn phòng

Tả khéo là tả sao cho người ta tìm lại được căn phòng. Vậy ta hãy quên đường hầm đi và chỉ giữ danh sách. Ở những điểm nào thì mọi đồng hồ trong đó chỉ 0? Đồng hồ $x-y$ chỉ 0 trên mặt phẳng đứng $x=y$, đồng hồ $y-z$ chỉ 0 trên mặt phẳng nghiêng $y=z$. Hai mặt phẳng cắt nhau theo một đường thẳng, và ở đó $x=y=z$. Đó chính là đường hầm.

![Hình 4. Hai đồng hồ trong danh sách, hai mặt phẳng. Chỉ đường hầm nằm trong cả hai.](figs/04-vi.svg)

Một điểm nằm ngoài đường hầm thế nào cũng bị một đồng hồ trong danh sách bắt được. Lấy $(1;\ 1;\ 2)$ chẳng hạn. Đồng hồ $x-y$ không nhận ra điều gì, nhưng $y-z$ chỉ $-1$. Với phòng $W$ nào và điểm $v$ nào ở bên ngoài cũng thế. Ta chọn được một cơ sở bắt đầu bằng các thanh nằm trong phòng, rồi đến $v$. Đồng hồ ứng với $v$ chỉ 0 trên mọi thanh khác, nên chỉ 0 trong cả phòng, còn tại $v$ nó chỉ 1.

Giờ ta đi chiều ngược lại. Có người mang đến vài đồng hồ cùng mọi tổ hợp của chúng. Đó có luôn là danh sách đầy đủ của một căn phòng nào đó không? Khi số chiều hữu hạn thì có. Giả sử những chiếc mang đến được ghép từ $\psi_1,\dots,\psi_r$, độc lập tuyến tính với nhau. Ta thêm đồng hồ cho đến khi có một cơ sở $\psi_1,\dots,\psi_n$ của $V^{*}$. Ở câu chuyện trước ta đã thấy viên thanh tra nào cũng có một cú đẩy trong túi. Vậy có những thanh $b_1,\dots,b_n$ mà các đồng hồ này cho toàn số một và số không: $\psi_i$ cho 1 với $b_i$ và cho 0 với các thanh khác. Ta lấy làm căn phòng mọi tổ hợp của $b_{r+1},\dots,b_n$. Đồng hồ nào cho 0 với những thanh ấy thì có hệ số 0 ở $\psi_{r+1},\dots,\psi_n$, nên là tổ hợp của $\psi_1,\dots,\psi_r$. Đó đúng là những chiếc đã mang đến. Vậy khi số chiều hữu hạn, phòng và danh sách ghép với nhau một đối một.

Phòng càng lớn thì danh sách càng nhỏ. Hãy xem điều đó trên hai mặt phẳng. Những điểm thuộc cả hai mặt phẳng làm thành đường hầm, mà danh sách của đường hầm thì *lớn* hơn cả hai danh sách kia: trong đó có $x-y$ của bên này, $y-z$ của bên kia và mọi tổng của chúng.

Bây giờ lấy mọi điểm của cả hai mặt phẳng, rồi lấy mọi tổng của những điểm ấy. Ta được cả khối đá. Đồng hồ nào chỉ 0 ở khắp nơi đó thì phải có tên trong cả hai danh sách, và chỉ còn chiếc bị đóng đinh là như vậy.

## Đồng hồ nào đọc được bóng?

Ở Chương 2 ta đã nhìn dọc theo một đường thẳng, khiến mọi điểm trên một đường song song chập lại thành một. Một đường gồm những điểm như thế là một lớp kề $v+W$, và ta gọi nó là một cái bóng. Hai điểm $(1;\ 0;\ 0)$ và $(3;\ 2;\ 2)$ có cùng một bóng dọc theo đường hầm, vì hiệu của chúng là $(2;\ 2;\ 2)$.

Bây giờ ta giao cái bóng ấy cho hai người. Người này đo ở $(1;\ 0;\ 0)$, người kia đo ở $(3;\ 2;\ 2)$. Với $x+y$, họ được 1 và 5 rồi cãi nhau. Với $x-y$, cả hai cùng được 1. Những đồng hồ đọc được chỉ từ cái bóng đúng là những chiếc chỉ 0 trong đường hầm, vì chỉ những chiếc ấy mới không hay biết khi có ai đi dọc theo nó. Vậy các đồng hồ của không gian thương chính là danh sách của ta:

$$(V/W)^{*}\cong W^0$$

![Hình 5. Hai điểm trên một đường song song với đường hầm. Đồng hồ x − y chỉ 1 ở cả hai, đồng hồ x + y chỉ 1 và 5.](figs/05-vi.svg)

## Khác với vuông góc

Alice nhớ ra một điều tương tự trong không gian thường ngày. Mọi mũi tên vuông góc với $(1;\ 1;\ 1)$ tạo thành một mặt phẳng, và các điểm của mặt phẳng ấy cũng có $a+b+c=0$. Vậy $W^0$ chẳng phải là mặt phẳng này sao?

Các con số thì giống. Nhưng mặt phẳng gồm những mũi tên, còn danh sách gồm những đồng hồ. Trên mặt đồng hồ chỉ có hai giờ, sự khác nhau lộ ra. Ở đó $1+1=0$, và trong không gian các cặp số, căn phòng $\{(0;\ 0),(1;\ 1)\}$ có $1\cdot1+1\cdot1=0$: mũi tên $(1;\ 1)$ vuông góc với chính nó. Căn phòng và những mũi tên vuông góc với nó là cùng một đường thẳng, nên không lấp đầy được không gian. Danh sách thì chẳng gặp rắc rối nào. Nó gồm chiếc đồng hồ bị đóng đinh và $x+y$, nên có số chiều 1, và $1+1=2$ lại đúng như thường. Linh hóa tử không cần đến góc, và nó dùng được trên mọi trường.

Trên chiếc kệ vô tận, phép ghép này hỏng mất một nửa. Từ danh sách ta vẫn tìm lại được căn phòng, nhưng các tổ hợp của những đồng hồ hệ số thì không phải danh sách của căn phòng nào. Chỉ đa thức 0 mới được tất cả chúng cho số 0, mà trong danh sách của *nó* phải có mọi đồng hồ, kể cả $\sigma$.

## Bức thư hỏng một chữ số

Nhiều tin nhắn gửi đi dưới dạng dãy chữ số 0 và 1 được một danh sách những số 0 canh giữ. Quy tắc đơn giản nhất nói: trong ba chữ số $x,y,z$, chọn chữ số cuối sao cho $x+y+z=0$ trên mặt đồng hồ chỉ có hai giờ. Các dãy được phép là $000,011,101,110$. Ta tùy ý chọn $x$ và $y$, sau đó $z$ không chọn được nữa, nên chúng tạo thành một căn phòng có số chiều 2. Danh sách của nó có số chiều $3-2=1$, và chiếc duy nhất không bị đóng đinh là $x+y+z$.

Máy gửi đi 101, dọc đường chữ số ở giữa bị hỏng. Nơi nhận được 111. Đồng hồ chỉ $1+1+1=1$, và người ta xin gửi lại thư. Người nhận không phải tra bảng mọi dãy được phép. Với tin nhắn dài, số dãy ấy nhiều đến mức không ai chép xuể, vậy mà chỉ vài đồng hồ là kiểm tra được hết. Nếu hai chữ số cùng hỏng thì chiếc đồng hồ này im lặng. Khi đó cần một danh sách dài hơn, tức là một căn phòng nhỏ hơn.

## Con đường đã đi

![Hình 6. Từ ngón tay kẹt trong lỗ đến phép ghép giữa phòng và danh sách.](figs/06-vi.svg)

Oliver rút được ngón tay ra và thuê luôn căn phòng. Cậu cất trong đó một cây kim đan.

::: {.verse}
**Tiền thuê**

| Chưa ai đặt bước vào trong,
| Tôi đành chỉ biết cái không của nhà.
| Đêm đen tôi vẫn tìm ra:
| Đồng hồ nín lặng, ấy là phòng tôi.
:::

Trên đường ra, Alice thấy một chiếc đồng hồ không treo cạnh đường hầm mà cũng không treo cạnh hai tay gạt. Nó treo ở tận đầu kia của một cỗ máy, chỗ mọi thứ đi ra. "Mấy chiếc ấy đứng ở lối vào cũng đọc được," bác ghi số nói. Làm sao đọc được một chiếc đồng hồ ở nơi nó không treo?

## Bí mật toán học

> **Linh hóa tử.** Cho $W$ là một không gian con của không gian vector $V$ trên $F$. Linh hóa tử của $W$ là $W^0=\{\varphi\in V^{*}:\varphi(w)=0\text{ với mọi }w\in W\}$. Nó là một không gian con của $V^{*}$.
>
> **Số chiều.** Với mọi $V$ ta có $(V/W)^{*}\cong W^0$. Nếu $V$ hữu hạn chiều thì $\dim W+\dim W^0=\dim V$.
>
> **Đường về.** Với mọi không gian con $W$, các vector mà mọi phiếm hàm của $W^0$ đều bằng 0 đúng là các vector của $W$. Nếu $V$ hữu hạn chiều thì $W\mapsto W^0$ ghép một đối một các không gian con của $V$ với các không gian con của $V^{*}$.
>
> **Hai căn phòng.** Với mọi không gian con, $(W_1+W_2)^0=W_1^0\cap W_2^0$. Trong trường hợp hữu hạn chiều còn có $(W_1\cap W_2)^0=W_1^0+W_2^0$.

$W^0$ đọc là "linh hóa tử của $W$". Số 0 ở đây không phải số mũ. $W_1+W_2$ là không gian của mọi tổng gồm một vector của $W_1$ và một vector của $W_2$, còn $\cap$ nghĩa là "thuộc cả hai".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Linh hóa tử $W^0$ | Mọi đồng hồ chỉ 0 trong đường hầm | Tả một không gian con bằng phương trình |
| Số chiều cộng lại | Phòng nhỏ, danh sách dài | Biết cần bao nhiêu phương trình |
| Những điểm mà mọi đồng hồ đều cho số 0 | Hai mặt phẳng cắt nhau ở đường hầm | Từ danh sách tìm lại căn phòng |
| Đồng hồ trên không gian thương | Hai người đọc một cái bóng | Biết đọc được gì từ một lớp kề |
| Khác với vuông góc | Mũi tên trong lòng đá, đồng hồ trên tường | Làm việc không cần góc, trên mọi trường |
| Chữ số kiểm tra | 111 bị phát hiện | Tìm lỗi trong tin nhắn |

## Thử nghĩ xem

1. Căn phòng là mặt phẳng $x-2y+z=0$. Trong danh sách của nó có gì? Danh sách có số chiều bao nhiêu?
2. Trong một không gian có số chiều 4, căn phòng do $(1;\ 0;\ 1;\ 0)$ và $(0;\ 1;\ 0;\ 1)$ sinh ra. Danh sách của nó lớn đến đâu? Hãy chỉ ra một cơ sở.
3. Một căn phòng nằm trong một căn phòng khác. Khi ấy hai danh sách liên quan với nhau thế nào?

::: {.answers}
**Lời giải.** 1. Đồng hồ $x-2y+z$ và các bội của nó, vậy số chiều là 1. Không thể hơn, vì căn phòng có số chiều 2 và $3-2=1$. 2. Đồng hồ $ax+by+cz+dt$ phải có $a+c=0$ và $b+d=0$. Danh sách có số chiều $4-2=2$, với cơ sở là $x-z$ và $y-t$. 3. Danh sách của phòng lớn nằm trong danh sách của phòng nhỏ. Chiếc nào chỉ 0 trong cả căn phòng lớn thì cũng chỉ 0 trong phòng nhỏ.
:::

## Ghi chú lịch sử

**Căn phòng chưa ai bước vào.** Năm 2017, một nhóm nghiên cứu gồm người Nhật, người Pháp và người Ai Cập báo tin có một khoảng trống lớn bên trong kim tự tháp Khufu. Chưa ai vào đó. Nó nằm phía trên Hành lang Lớn và dài ít nhất 30 mét. Nhóm đã đặt những dụng cụ đếm muon, loại hạt lúc nào cũng rơi từ tầng cao khí quyển xuống. Đá giữ lại một phần số hạt ấy, nên chỗ nào thiếu đá thì hạt lọt tới nhiều hơn. Những tấm phim đặt trong phòng Hoàng hậu, một loại máy đếm thứ hai ở cùng phòng và một loại thứ ba bên ngoài kim tự tháp đều chỉ về một chỗ. Khoảng trống ấy dùng để làm gì thì các tác giả không biết.

*Nguồn: K. Morishima và các cộng sự, "Discovery of a big void in Khufu's Pyramid by observation of cosmic-ray muons", Nature, 2017, arXiv 1711.01576.*

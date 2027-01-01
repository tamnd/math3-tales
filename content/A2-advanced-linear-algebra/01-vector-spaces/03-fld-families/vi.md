---
title: Kệ dài vô tận, giỏ nhỏ xíu
form: 2
quote: "Tớ sắp tới nơi rồi. Từ sáng đến giờ lúc nào tớ cũng sắp tới nơi."
by: "Oliver, đâu đó dọc theo kệ hàng"
---

Cái giỏ cho khách của kho chỉ đựng được chừng một người xách nổi. Kệ công thức thì không có điểm cuối. Ở giữa hai thứ ấy là ông Forsolk, không đứng mà ngồi, và ông đã buộc vào quai giỏ một mẩu giấy: *Lấy lọ nào cũng được. Mỗi lọ bao nhiêu cũng được. Nhưng chỉ hữu hạn lọ.*

Ông có trữ công thức pha sẵn đâu. Ai mà đoán được khách sẽ đặt gì? Trên kệ là những cái lọ, lọ nọ sau lọ kia, hết tầm đèn vẫn còn, nhãn ghi $1$, $x$, $x^2$, $x^3$ và cứ thế. Khách mang đơn đến, lấy ở vài lọ phần mình cần rồi về nhà tự pha. Mỗi đơn là một công thức như ở truyện 1.2, tức là một đa thức: các số nhân với lũy thừa của $x$, cộng lại. Các số lấy trong một trường đã thống nhất, ở đây là các số hữu tỉ, và lượng lấy có thể là số âm.

![Hình 1. Dãy lọ trên kệ và cái giỏ cho đơn 3 − x + 2x⁴. Lọ thứ nhất lấy 3, lọ thứ hai lấy −1, lọ thứ năm lấy 2. Mọi lọ khác ở lại trên kệ.](figs/01-vi.svg)

Đơn $3-x+2x^4$ cần ba lọ. Đơn có một nghìn hạng tử cần một nghìn lọ, giỏ ấy nặng thật, nhưng vẫn là một cái giỏ. Vậy là những lọ này đủ dùng: công thức nào cũng có một lũy thừa cao nhất, và sau lũy thừa ấy không phải đụng tới lọ nào nữa.

Rồi có người đem đến một đơn cho kệ bên cạnh, trông như đơn dễ nhất trong ngày. Liệu cái giỏ ấy có đủ cho cả đơn này không?

## Mỗi thứ một lọ

Kệ bên cạnh xếp các dãy số. Đây không phải những tờ phiếu ngắn ghi hai số như ở kệ đầu tiên, mà là dãy số dài vô tận, hết số này đến số khác. Lọ bày phía trước chứa những dãy số đơn giản nhất, chỉ có đúng một số 1:

$$\begin{gathered}e_1=(1,0,0,0,\dots)\\ e_2=(0,1,0,0,\dots)\\ e_3=(0,0,1,0,\dots)\end{gathered}$$

Đơn đặt là dãy số $(1,1,1,1,\dots)$, toàn số 1. "Mỗi thứ một lọ," Oliver nói, xách giỏ lên và đi dọc theo kệ. Mọi người còn nghe tiếng cậu một lúc, một bước chân lại một tiếng lách cách, một bước chân lại một tiếng lách cách. Rồi không nghe thấy gì nữa, và giáo sư ngồi xuống giở báo ra đọc.

Lúc Oliver quay về, cậu có 23 lọ và không nhấc thêm được lọ nào. Alice đem pha. Ra một dãy số có 23 số 1, sau đó là số 0 kéo dài vô tận. Cậu đi lần nữa và mang về 43 lọ. Dãy số có 43 số 1, sau đó là số 0 kéo dài vô tận.

![Hình 2. Đơn đặt và ba cái giỏ. Giỏ nào cũng có một lọ cuối cùng, và phía sau lọ ấy chỉ còn số 0.](figs/02-vi.svg)

::: {.verse}
**Mỗi thứ một lọ**

| Đi qua từng lọ, từng hàng,
| Mỗi nơi một lọ, khẽ khàng lấy ra.
| Đếm hai mươi lọ thêm ba,
| Phía sau lọ cuối vẫn là số không.
|
| Lại đi, lọ nặng chất chồng,
| Hai mươi số một thẳng dòng thêm ngay.
| Ngó sau lọ cuối, ô hay,
| Số không nguyên đó, vẫn bày như xưa.
:::

Với 23 lọ, có vô số chỗ sai, và với 43 lọ, số chỗ sai vẫn vô tận như thế. Tay khỏe hơn cũng chẳng ích gì. Một cái giỏ đựng hữu hạn lọ, nên có một lọ đứng xa nhất trên kệ, và sau vị trí của lọ ấy, thứ pha ra chỉ còn số 0. Dùng những lọ này, ta lấy được đúng những dãy số kết thúc bằng toàn số 0.

Mà đó lại là người quen. Cứ viết lần lượt các lượng trong một công thức ra, ta được đúng một dãy số như thế.

| Công thức | Lượng của $1,x,x^2,x^3,x^4,\dots$ |
|---|---|
| $3-x+2x^4$ | $(3,-1,0,0,2,0,0,\dots)$ |
| $1+x$ | $(1,1,0,0,0,0,0,\dots)$ |
| không có công thức nào | $(1,1,1,1,1,1,1,\dots)$ |

Sao không cho phép giỏ đựng vô hạn lọ? Ở những phần khác của toán học, người ta có cộng vô hạn thứ thật. Nhưng khi ấy phải nói rõ thế nào là một tổng ngày càng gần tới một vector nào đó, mà muốn vậy thì phải đo được khoảng cách. Tám điều luật của truyện 1.2 không nói gì về khoảng cách. Theo những luật ấy, ta cộng được hai thứ, rồi thêm thứ ba, và cứ thế cộng được hữu hạn thứ, bao nhiêu cũng được.

Những gì pha được trong một cái giỏ có tên riêng. **Tổ hợp tuyến tính** của một số vector là tổng của hữu hạn vector trong đó, mỗi vector nhân với một số của trường. Những số ấy, tức là các lượng lấy ở mỗi lọ, gọi là **hệ số**. Tất cả những gì pha được từ một họ các lọ gọi là **không gian sinh** bởi họ ấy. Nếu pha được mọi thứ trên kệ, ta nói họ ấy **sinh ra** cả không gian, và gọi đó là một **hệ sinh**.

## Một món hàng, hai hóa đơn

Với mỗi giỏ, ông Forsolk viết một hóa đơn, ghi lấy bao nhiêu ở lọ nào. Có hôm, một người phụ việc muốn chiều khách. Bên cạnh lọ $1$ và lọ $x$, anh ta đặt thêm một lọ thứ ba pha sẵn: $1+x$. Từ đó ở cửa kho ngày nào cũng cãi nhau. Hai người khách xách cùng một thứ trong giỏ mà hóa đơn thì khác nhau.

![Hình 3. Cùng một thứ pha ra là 1 + x mà có hai hóa đơn. Đó là vì lọ thứ ba pha được từ hai lọ kia.](figs/03-vi.svg)

Một họ vector là **độc lập tuyến tính** nếu thứ gì pha được từ họ ấy cũng chỉ có một hóa đơn. Muốn thử, chỉ cần xét riêng $\mathbf 0$. Nếu một món nào đó có hai hóa đơn khác nhau, hãy lấy hóa đơn này trừ hóa đơn kia. Còn lại là một hóa đơn có lượng khác 0, thế mà pha ra lại được $\mathbf 0$. Vậy một họ là độc lập tuyến tính khi và chỉ khi $\mathbf 0$ chỉ có một hóa đơn duy nhất là giỏ không. Với ba lọ của người phụ việc thì còn hóa đơn nữa: 1 phần lọ $1$, 1 phần lọ $x$ và $-1$ phần lọ $1+x$. Bày hai lần cùng một lọ cũng làm mất tính độc lập: lấy 1 phần ở lọ này và $-1$ phần ở lọ kia là ra $\mathbf 0$.

Một họ vừa độc lập tuyến tính vừa sinh ra cả không gian thì gọi là một **cơ sở**. Khi ấy mỗi thứ trên kệ đều đóng gói được, và chỉ theo một cách. Ở tập A1, một cơ sở có hai hoặc ba phần tử. Bây giờ có thể có vô hạn phần tử, nhưng mỗi đơn hàng chỉ dùng tới vài phần tử.

| Các lọ cho kệ công thức | Đơn nào cũng pha được? | Chỉ một hóa đơn? | Cơ sở? |
|---|---|---|---|
| $1,\ x,\ x^2,\ x^3,\dots$ | có | có | có |
| $1,\ x,\ 1+x$ | không, thiếu $x^2$ | không | không |
| $1,\ x^2,\ x^4,\ x^6,\dots$ | không, thiếu $x$ | có | không |
| $1,\ x,\ x^2,\dots$ và thêm $1+x$ | có | không | không |
| $1,\ 1+x,\ 1+x+x^2,\dots$ | có | có | có |

Dòng cuối mới lạ. Trừ lọ đầu tiên, chẳng lọ nào là một lũy thừa đứng riêng. Nhưng lấy lọ thứ ba trừ lọ thứ hai thì được $x^2$, và cứ thế, mỗi lũy thừa hiện ra khi lấy một lọ trừ đi lọ đứng ngay trước. Hóa đơn cũng chỉ có một: lọ lớn nhất trong giỏ có một lũy thừa mà các lọ khác không có, nên không gì khử đi được.

![Hình 4. Các lọ 1, 1 + x, 1 + x + x², ... viết thành hàng ghi lượng. Lấy một hàng trừ hàng ngay trên thì còn đúng một lũy thừa.](figs/04-vi.svg)

Vậy cơ sở là thứ ta chọn. Không gian vẫn thế, chỉ hóa đơn thay đổi: với các lọ ở dòng đầu của bảng, $x^2$ cần một lọ, còn với các lọ ở dòng cuối thì cần hai lọ, 1 phần lọ $1+x+x^2$ và $-1$ phần lọ $1+x$.

## Thêm một lọ nữa có đủ không?

Kệ công thức có thể chỉ cần hữu hạn lọ không? Giả sử có người chọn một số lọ, một trăm lọ chẳng hạn. Trong mọi lũy thừa có mặt ở đó, phải có một lũy thừa cao nhất, ví dụ $x^{70}$. Thế thì $x^{71}$ không pha được. Vậy chữ "vô tận" trên cánh cửa này là hoàn toàn đúng.

Còn kệ kia, kệ chứa mọi dãy số vô tận? Oliver có một kế. Nếu $(1,1,1,\dots)$ không pha được thì cứ đặt luôn dãy số ấy lên kệ thành một lọ. Alice pha thử vài giỏ với lọ ấy. Bây giờ dãy số có thể kết thúc bằng toàn số 5, hoặc toàn một phần hai, nhưng sau một vị trí nào đó, dãy số nào cũng chỉ lặp lại một số. Người khách kế tiếp đặt $(1,2,3,4,\dots)$, và cậu đứng ngẩn ra.

![Hình 5. Thêm lọ toàn số 1, thứ pha ra vẫn không đổi kể từ một vị trí nào đó. Dãy số 1, 2, 3, 4, ... thì không bao giờ như vậy.](figs/05-vi.svg)

Cứ đặt cả dãy số này lên kệ. Khi ấy khách lại hỏi mua $(1,4,9,16,\dots)$. Nếu cho phép có lọ số 1, lọ số 2, lọ số 3, cứ thế mãi không hết, thì chuyện này có hồi kết không? Khi lượng là số hữu tỉ, ta trả lời được là không, vì lúc ấy có thể đánh số tất cả các giỏ. Trước hết là những giỏ chỉ dùng lọ số 1, với lượng $-1$, 0 hoặc 1. Kế đó là những giỏ dùng lọ số 1 và số 2, với lượng là những phân số có tử và mẫu không quá 2, tức là 7 lượng và $7\cdot7=49$ giỏ. Rồi tới các lọ từ số 1 đến số 3 với tử và mẫu không quá 3, và cứ thế. Mỗi bước chỉ có hữu hạn giỏ, và giỏ nào rồi cũng tới lượt. Nhưng các dãy số vô tận thì không liệt kê hết thành dòng 1, dòng 2, dòng 3 được, dù chỉ xét những dãy số gồm toàn 0 và 1. Tập F1 đã chỉ ra điều này ở chương về tập vô hạn: đưa ra bảng liệt kê nào, ta cũng viết được một dãy số khác dòng thứ nhất ở vị trí thứ nhất, khác dòng thứ hai ở vị trí thứ hai, và cứ thế, nên không có mặt trong bảng. Vậy khi lượng là số hữu tỉ, một dãy lọ đánh số được không đủ cho kệ này, dù khéo chọn đến mấy. (Khi lượng là số thực thì điều này vẫn đúng. Nhưng số thực không đánh số hết được, nên phải chứng minh cách khác, và ta không làm ở đây.)

## Con đường đã đi

![Hình 6. Con đường của truyện này. Hai câu hỏi về cơ sở có câu trả lời khác nhau khi các lọ khác nhau.](figs/06-vi.svg)

::: {.verse}
**Luật của cái giỏ**

| Cơ sở lo hai việc:
| Pha mọi đơn ngắn, dài,
| Mà món nào cũng chỉ
| Một hóa đơn, không hai.
|
| Kệ dài không thấy cuối,
| Mỗi đơn chẳng là bao.
| Đếm, trả tiền, xách giỏ,
| Kệ không vơi chút nào.
:::

Oliver trả 43 cái lọ về đúng chỗ, mất đến tận bữa tối. Ông Forsolk lấy ra một tấm thẻ trắng cho kệ chứa mọi dãy số vô tận. Trên tấm thẻ như thế, ông vẫn ghi tên các lọ. Lần này cây bút cứ dừng giữa chừng. Một dãy lọ đánh số được là chưa đủ. Liệu kệ này có cơ sở không?

## Bí mật toán học

> Cho $V$ là không gian vector trên trường $F$, và $(v_i)$ là một họ vector trong $V$, hữu hạn hay vô hạn.
>
> **Tổ hợp tuyến tính:** tổng $a_1v_{i_1}+a_2v_{i_2}+\dots+a_nv_{i_n}$ của hữu hạn phần tử trong họ, với $a_1,\dots,a_n$ thuộc $F$.
>
> **Không gian sinh:** tập mọi tổ hợp tuyến tính của họ. Đó là một không gian con của $V$.
>
> **Độc lập tuyến tính:** nếu $a_1v_{i_1}+\dots+a_nv_{i_n}=\mathbf 0$ với các phần tử khác nhau của họ thì $a_1=\dots=a_n=0$.
>
> **Cơ sở:** họ độc lập tuyến tính có không gian sinh là $V$. Một họ là cơ sở khi và chỉ khi mỗi $v$ trong $V$ là tổ hợp tuyến tính của họ theo đúng một cách.
>
> **Ví dụ:** các lũy thừa $1,x,x^2,\dots$ là một cơ sở của $F[x]$, không gian các đa thức, và không họ hữu hạn nào là cơ sở của không gian ấy.
>
> **Ví dụ:** trong không gian mọi dãy số vô tận, không gian sinh bởi $e_1,e_2,e_3,\dots$ là tập các dãy số chỉ còn số 0 kể từ một vị trí nào đó.

Cách đọc các ký hiệu: $v_{i_1}$ là phần tử đầu tiên được lấy ra khỏi họ, dù trên kệ phần tử ấy mang số $i_1$ nào. Họ rỗng được coi là độc lập tuyến tính, và không gian sinh bởi họ rỗng là $\{\mathbf 0\}$. "Theo đúng một cách" nghĩa là các phần tử được dùng với lượng khác 0 lần nào cũng như nhau, và các lượng cũng vậy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổ hợp tuyến tính | Một cái giỏ có hữu hạn lọ | Nói rõ "pha được từ" nghĩa là gì |
| Không gian sinh | Mọi thứ có thể mang về nhà | Biết đơn nào làm được |
| Độc lập tuyến tính | Một món, một hóa đơn | So hai kết quả bằng cách so các lượng |
| Cơ sở | Cả hai điều cùng lúc | Đổi một vector thành các số |
| Dãy số kết thúc bằng toàn số 0 | Oliver với 23 số 1 | Phân biệt "tất cả" với "hữu hạn trong số đó" |

## Thử nghĩ xem

1. Hãy đóng gói $7+6x+4x^2$ bằng các lọ $1$, $1+x$ và $1+x+x^2$.
2. Ba lọ $1-x$, $x-x^2$ và $1-x^2$ có độc lập tuyến tính không?
3. Một kệ chứa mọi dãy số vô tận không đổi kể từ một vị trí nào đó. Hãy tìm một cơ sở cho kệ ấy.

::: {.answers}
**Lời giải.** 1. Chỉ lọ thứ ba có $x^2$, nên lấy 4 phần lọ này. Được $4+4x+4x^2$, còn thiếu $3+2x$. Lấy 2 phần lọ thứ hai, được $2+2x$, rồi 1 phần lọ thứ nhất. Hóa đơn là 1, 2, 4. 2. Không. Lọ thứ nhất cộng lọ thứ hai ra lọ thứ ba: $(1-x)+(x-x^2)=1-x^2$. 3. Các lọ $e_1,e_2,e_3,\dots$ cùng với dãy số $(1,1,1,\dots)$. Nếu một dãy số luôn bằng $c$ kể từ một vị trí nào đó, hãy lấy $c$ phần dãy số toàn số 1. Phần còn thiếu là một dãy số kết thúc bằng toàn số 0, nên chỉ cần thêm hữu hạn lọ $e_i$. Hóa đơn chỉ có một: số $c$ đọc được ở phía xa của dãy số, và khi ấy mọi lượng khác đều đã định.
:::

## Ghi chú lịch sử

**Tính toán với cái chưa biết.** Al-Samawal lớn lên ở Baghdad vào thế kỷ 12 và bắt đầu học toán khi khoảng mười ba tuổi. Trong cuốn al-Bahir, ông làm việc với $x$, $x^2$, $x^3$ và các lũy thừa tiếp theo, cả với các lũy thừa của một chia cho $x$. Ông cộng, trừ, nhân, chia những biểu thức ấy. Ông viết rằng ta có thể tính trên những cái chưa biết bằng mọi công cụ của số học, hệt như người làm số học tính trên những số đã biết. Ông cũng tính với số 0 và số âm. Theo ông, lấy một lượng dương ra khỏi một lũy thừa trống thì còn lại chính lượng ấy, nhưng âm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Ibn Yahya al-Maghribi Al-Samawal", MacTutor, University of St Andrews.*

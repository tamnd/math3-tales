---
title: Nhân với một công thức
form: 2
quote: "Xin ghi rõ muốn nhân với mấy. Ghi 'nhiều nhiều' là chúng tôi trả phiếu."
by: "In sẵn trên mọi phiếu đặt hàng của kho khuôn"
---

Phiếu đặt hàng của kho khuôn có ba dòng: *cái gì*, *nhân với mấy*, và *bao giờ lấy*. Kho là một căn hầm dài trong Xưởng Tối, kệ cao tới trần, trên kệ xếp toàn biển đồng, mỗi cỗ máy trong xưởng có một tấm. Trông kho là bà thợ khuôn. Bà đội chiếc mũ có gắn đèn, và bà tin giấy tờ hơn tin người. Vì thế khi Oliver hỏi cỗ máy trên bàn thợ dùng để làm gì, bà không đáp mà đẩy sang cho cậu một tờ phiếu. Dòng đầu cậu ghi một mũi tên, $(1,0)$. Dòng cuối cậu ghi "càng sớm càng tốt". Dòng giữa đáng lẽ phải là một con số, nhưng Oliver đang mải nghĩ chuyện khác nên viết $3+2x$.

Alice nhắc rằng đó là công thức, có phải con số đâu mà nhân. Cô bé nói thì nói, bà thợ khuôn vẫn đọc phiếu hai lượt, thấy dòng nào cũng đã điền, bèn đóng dấu rồi đi làm.

Nhân một mũi tên với một công thức thì được cái gì?

## Mỗi chữ x là một nhịp

Cỗ máy trên bàn có hai mặt số, và hai con số trên đó chính là mũi tên của nó. Mỗi lần dùng máy gọi là một nhịp. Qua một nhịp, cỗ máy này xoay mũi tên của mình sang trái một phần tư vòng, nên $(a,b)$ trở thành $(-b,a)$.

Bà thợ khuôn phải tìm cho chữ $x$ một ý nghĩa, và bà lấy ngay thứ duy nhất trên bàn đang ngồi chờ việc. Chữ $x$ trên phiếu là một nhịp của máy. Vậy $x$ nhân $(1,0)$ là mũi tên sau một nhịp, tức $(0,1)$. Còn $x^2$ nhân $(1,0)$ là mũi tên sau hai nhịp, tức $(-1,0)$. Con số thường thì vẫn làm việc cũ từ hồi tiểu học: $3$ nhân một mũi tên là ba bản của mũi tên ấy, máy đứng yên. Gặp cả một công thức thì làm từng món rồi cộng lại. Với phiếu của Oliver, đó là ba bản của mũi tên, thêm hai bản của mũi tên sau một nhịp:

$$(3+2x)\cdot(1,0)=3\,(1,0)+2\,(0,1)=(3,2)$$

![Hình 1. Tờ phiếu và món hàng: ba bản của mũi tên, rồi hai bản của mũi tên sau một nhịp.](figs/01-vi.svg)

| Ghi trên phiếu | Việc phải làm | Giao cho mũi tên (1, 0) |
|---|---|---|
| $3$ | ba bản, không nhịp nào | $(3,0)$ |
| $x$ | một nhịp | $(0,1)$ |
| $x^2$ | hai nhịp | $(-1,0)$ |
| $1+x$ | một bản ngay, một bản sau một nhịp | $(1,1)$ |
| $3+2x$ | ba bản ngay, hai bản sau một nhịp | $(3,2)$ |

Trong sách, công thức kiểu này gọi là **đa thức**. Ở Chương 5, ta từng thay chữ $x$ bằng một cỗ máy, và công thức cho ra một cỗ máy khác. Tờ phiếu cũng làm thế, rồi cho mũi tên chạy qua.

## Dấu nhân ấy có xứng đáng không?

Alice không ưng dấu chấm đứng giữa công thức và mũi tên. Dấu chấm thì ai mà chẳng viết được. Đã gọi là nhân thì phải cư xử như phép nhân. Nhân với $2$ rồi nhân với $5$ cũng bằng nhân một lần với $10$, đúng không nào? Cô bèn nộp liền hai phiếu, phiếu nào cũng ghi $1+x$. Oliver chỉ nộp một phiếu, ghi sẵn tích của chúng, $(1+x)^2=1+2x+x^2$.

Phiếu đầu của Alice biến $(1,0)$ thành $(1,1)$. Phiếu sau lấy $(1,1)$, cộng thêm chính mũi tên ấy sau một nhịp, tức $(-1,1)$. Cô được $(0,2)$. Bên Oliver, bà thợ khuôn cộng một bản $(1,0)$, hai bản $(0,1)$ và một bản $(-1,0)$. Cậu cũng được $(0,2)$.

![Hình 2. Hai phiếu 1 + x nối nhau, hoặc một phiếu ghi tích của chúng. Đường nào cũng dẫn tới (0, 2).](figs/02-vi.svg)

Đây không phải chuyện may rủi. Hai nhịp rồi thêm ba nhịp là năm nhịp, y như $x^3\cdot x^2=x^5$. Máy lại tuyến tính, nên nhịp của một tổng bằng tổng các nhịp. Khi nhân hai đa thức với nhau, bạn chỉ dùng đúng hai điều đó. Nhờ thế các quy tắc cũ vẫn giữ nguyên với mọi cặp công thức và mọi cỗ máy tuyến tính. Cộng trước hay cộng sau, nhân một lượt hay nhân hai lượt, kết quả đều như nhau.

Nếu các mũi tên được nhân với những con số của một trường, ta có một không gian vector. Nếu chúng được nhân với công thức theo cách trên, ta có một **môđun** trên các đa thức. Từ này chỉ nói: các công thức cộng được, nhân được với nhau, còn chia thì chưa chắc. Vì sao không chia được? Oliver sắp biết đây.

## Gói hàng

Đã cư xử như phép nhân thì tớ cứ coi là phép nhân, Oliver bảo. Với con số, tích chỉ bằng $0$ khi có một thừa số bằng $0$. Cậu ghi $x^2+1$ lên phiếu, lấy luôn mũi tên $(3,2)$ vừa được giao, và ở dòng thứ ba cậu ghi "hôm nay".

Hàng đến, thắt nơ đàng hoàng. Trong lớp giấy là một cái hộp, trong hộp là giấy lụa, trong giấy lụa là $(0,0)$.

Bà thợ khuôn không nhận trả hàng. Bà viết phép tính lên nắp hộp cho cậu xem. Hai lần xoay một phần tư vòng là nửa vòng, nên $x^2$ biến $(3,2)$ thành $(-3,-2)$. Số $1$ trong công thức cộng thêm mũi tên cũ vào, mà $(-3,-2)+(3,2)=(0,0)$. Mũi tên $(a,b)$ nào cũng vậy, vì nửa vòng của nó là $(-a,-b)$. Thành ra $x^2+1$ nhân mũi tên nào cũng ra vector $\mathbf 0$, trong khi công thức ấy khác $0$, mà mũi tên cũng khác $\mathbf 0$.

![Hình 3. Thứ nằm trong hộp. Mũi tên và mũi tên xoay nửa vòng triệt tiêu nhau.](figs/03-vi.svg)

::: {.verse}
**Gói hàng thắt nơ**

| Gói hàng đến, thắt nơ hồng
| Oliver mở, tay không chịu rời
| Lụa này lụa nữa chào mời
| Dưới cùng chỉ có một đôi số không
|
| "Ba và hai, thế là xong?"
| "Xoay thêm hai nhịp, nửa vòng, đối nhau
| Đem xuôi bù ngược cho mau
| Cộng vào là hết, còn đâu mà tìm!"
:::

Giả sử $5v=\mathbf 0$. Nhân hai bên với $\frac15$, ta thấy $v$ vốn đã là $\mathbf 0$. Với $x^2+1$ thì không phiếu nào làm được như thế, vì công thức nào nhân $\mathbf 0$ cũng ra $\mathbf 0$, chẳng ra lại $(3,2)$. Từ đó còn suy ra thêm một điều: nếu đem nhân bằng công thức thì các mũi tên này không có cơ sở. Trong một cơ sở, muốn tổ hợp bằng $\mathbf 0$ thì mọi hệ số phải bằng $0$. Ở đây chỉ một mũi tên thôi cũng đã ra $\mathbf 0$ với hệ số $x^2+1$.

Được cái, trên cỗ máy này $x^2$ làm đúng việc của $-1$, nên đơn dài hóa ngắn. Lấy $x^{10}+3x$, một phiếu đòi tới mười nhịp. Ta có $x^{10}=(x^2)^5$, nó làm việc như $(-1)^5=-1$. Cả tờ phiếu rút lại còn $-1+3x$, chạy một nhịp là xong. Mũi tên $(1,0)$ thành $(-1,3)$.

![Hình 4. Các lũy thừa của x trên máy xoay một phần tư vòng. Cứ bốn lũy thừa lại về 1, nên phiếu dài nào cũng rút ngắn được.](figs/04-vi.svg)

Với máy nào cũng rút ngắn được bằng một phép chia. Ta chia công thức dài cho công thức ngắn nhất làm rỗng mọi gói hàng, ở đây là $x^2+1$, rồi chỉ việc làm theo phần dư. Công thức ngắn nhất ấy ở Chương 5 mang tên **đa thức tối tiểu**. Một công thức làm rỗng mọi gói hàng khi và chỉ khi nó là bội của đa thức tối tiểu. Nếu không là bội thì phép chia còn dư, mà phần dư nếu cũng làm rỗng mọi gói hàng thì hóa ra lại có một công thức ngắn hơn nữa.

## Dòng thứ tư

Người khách tiếp theo cũng đặt $3+2x$, cho mũi tên $(1,1)$. Nhưng trong lúc đó bà thợ khuôn đã thay tấm biển trên máy. Bây giờ mỗi nhịp nhân đôi mặt số thứ nhất và nhân ba mặt số thứ hai. Một nhịp biến $(1,1)$ thành $(2,3)$, nên hàng giao là $3\,(1,1)+2\,(2,3)=(7,9)$. Nếu còn máy cũ thì hàng phải là $3\,(1,1)+2\,(-1,1)=(1,5)$.

![Hình 5. Cùng một phiếu, cùng một mũi tên, nhưng hai cỗ máy. Hàng giao ra khác nhau.](figs/05-vi.svg)

Bà thợ khuôn kẻ bảng so hai cỗ máy. Ở dòng cuối, căn phòng là phần không gian mà máy không bao giờ bước ra khỏi, tức một không gian con bất biến.

| | Máy xoay một phần tư vòng | Mặt số 1 nhân 2, mặt số 2 nhân 3 |
|---|---|---|
| $(3+2x)\cdot(1,1)$ | $(1,5)$ | $(7,9)$ |
| Công thức ngắn nhất làm rỗng mọi gói hàng | $x^2+1$ | $(x-2)(x-3)=x^2-5x+6$ |
| Các căn phòng của máy, trên số thực | chỉ có $\mathbf 0$ và cả mặt phẳng | có thêm hai trục |

Dòng giữa của bảng, phần máy mới, kiểm tra rất nhanh. Mặt số thứ nhất chỉ biết số $2$, mặt số thứ hai chỉ biết số $3$, nên công thức $p$ đưa $(a,b)$ tới $(p(2)\,a,\ p(3)\,b)$. Dùng $x-2$ thì mặt số thứ nhất về $0$, dùng $x-3$ thì mặt số thứ hai về $0$, dùng tích của chúng thì cả hai cùng về $0$.

Còn các căn phòng? Đã ở trong phòng thì chạy máy, nhân bản hay cộng cũng không ra khỏi phòng, nên công thức nào cũng chịu. Nói theo ngôn ngữ môđun, đó là một **môđun con**. Máy xoay chỉ có hai căn phòng, vì một mũi tên và chính nó sau một phần tư vòng vuông góc với nhau, và hai mũi tên như vậy đủ để tới khắp mặt phẳng. Ở máy mới, $(a,b)$ thành $(2a,3b)$. Nếu cả hai số đều khác $0$ thì đó là một hướng mới, và hai mũi tên cũng tới được khắp mặt phẳng. Vậy máy mới chỉ thêm được hai trục.

Phiếu nào cũng phải ghi dùng máy nào. Vẫn mũi tên ấy, vẫn công thức ấy, nhưng mỗi cỗ máy tạo ra một môđun khác. Bà thợ khuôn thở dài và cho in thêm dòng thứ tư: *trên máy nào*.

## Lắp nhầm hai mặt số

Lúc Oliver bê máy xoay về kệ, cả hai mặt số cùng rơi ra. Cậu vặn lại, cái bên trái sang bên phải, cái bên phải sang bên trái. Mũi tên $(3,2)$ bây giờ đọc là $(2,3)$. Tấm biển cũng phải viết lại, vì qua mỗi nhịp $(a,b)$ thành $(b,-a)$. Trên biển là những con số mới. Vậy đây có phải một cỗ máy mới không?

Hai bạn thử lại phiếu $3+2x$. Mũi tên $(1,0)$ ngày trước giờ đọc là $(0,1)$. Sau một nhịp nó thành $(1,0)$, nên hàng giao là $3\,(0,1)+2\,(1,0)=(2,3)$. Đó chính là câu trả lời cũ $(3,2)$, chỉ có điều hai mặt số đã đổi chỗ.

![Hình 6. Chạy một nhịp rồi đổi chỗ, hoặc đổi chỗ rồi chạy một nhịp. Hai đường gặp nhau, nên hai tấm biển nói về cùng một cỗ máy.](figs/06-vi.svg)

Đổi chỗ là một phép phiên dịch $S$ từ mũi tên cũ sang mũi tên mới. Phép ấy tuyến tính và không đánh mất gì. Nó lại đi đều bước với máy: chạy rồi dịch hay dịch rồi chạy đều ra một kết quả. Đúng với một nhịp thì cũng đúng với hai nhịp, mười nhịp, với các bản sao và các tổng, nghĩa là đúng với mọi công thức. Khi đó hai môđun chỉ khác nhau ở cách gọi tên mũi tên, và người ta nói chúng **đẳng cấu**. Ngược lại, mọi phép phiên dịch giữa hai môđun đều đi đều bước với tờ phiếu $x$, mà phiếu ấy chính là một nhịp. Vậy môđun đẳng cấu thì hai tấm biển là của cùng một máy. Hai tấm biển như thế gọi là hai ma trận **đồng dạng**. Ở Chương 6 của A1, từ ấy có nghĩa là một ánh xạ viết trong hai cơ sở.

## Con đường đã đi

![Hình 7. Từ một tờ phiếu điền nhầm tới hai cỗ máy hóa ra chỉ là một.](figs/07-vi.svg)

::: {.verse}
**Cách điền phiếu**

| Số bao nhiêu, bấy bản sao
| Theo từng chữ x máy vào việc ngay
| Bao nhiêu thứ gộp một tay
| Hai tờ phiếu nối, tích thay một tờ
|
| Phép chia thì chớ có mơ
| Có nhân với có, bất ngờ ra không
| Nhớ ghi tên máy vào trong
| Phiếu như nhau cả, đừng mong cùng hàng
:::

Chương 6 còn để lại một câu hỏi. Cầu thang nào ở đó cũng ứng với một nghiệm của đa thức đặc trưng, mà với máy xoay thì $x^2+1$ chẳng có nghiệm nào trong những con số ta mang theo. Biết làm sao? Trên các tờ phiếu này không ai đòi nghiệm cả. Chép, chạy và cộng là đủ. Cả chương sẽ làm việc theo cách ấy.

Oliver xem lại món hàng đầu tiên. Với $3+2x$, cậu đã nhận $(3,2)$ từ mũi tên $(1,0)$. Với $5-4x$, cậu sẽ nhận $(5,-4)$. Hóa ra chỉ từ một mũi tên $(1,0)$, các tờ phiếu tới được mọi mũi tên của mặt phẳng. Có phải cỗ máy nào cũng có một mũi tên như thế, một mình lo được tất cả?

## Bí mật toán học

> Cho $V$ là một không gian vector trên trường $F$ và $T\colon V\to V$ là một ánh xạ tuyến tính. Với đa thức $p=c_0+c_1x+\dots+c_kx^k$ có hệ số trong $F$ và vector $v$, đặt
>
> $$p\cdot v=p(T)v=c_0v+c_1Tv+\dots+c_kT^kv.$$
>
> **Các quy tắc.** $p(u+v)=pu+pv$, $\ (p+q)v=pv+qv$, $\ (pq)v=p(qv)$, $\ 1v=v$. Cùng với chúng, $V$ là một **môđun** trên $F[x]$, viết là $V_T$.
>
> **Từ điển.** Các môđun con của $V_T$ là các không gian con bất biến của $T$. Nếu $V$ có số chiều hữu hạn, những đa thức đưa mọi $v$ về $\mathbf 0$ là các bội của đa thức tối tiểu $m_T$.
>
> **Cùng một cỗ máy.** Với hai ma trận $A$ và $B$ cỡ $n\times n$ trên $F$, hai môđun $V_A$ và $V_B$ đẳng cấu khi và chỉ khi có ma trận khả nghịch $S$ với $SA=BS$. Điều đó nói rằng $A$ và $B$ **đồng dạng**.

Cách đọc các ký hiệu: $F[x]$ là tập hợp mọi đa thức có hệ số trong $F$. Chữ $T$ là cỗ máy, $T^k$ là $k$ nhịp của nó. Trong $p(T)$, hằng số $c_0$ nghĩa là $c_0$ bản, không chạy nhịp nào. $V_A$ là không gian mọi bộ $n$ số của $F$, với tấm biển $A$ làm máy. Đẳng thức $SA=BS$ đọc từ phải sang: chạy một nhịp của $A$ rồi phiên dịch cũng bằng phiên dịch rồi chạy một nhịp của $B$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Công thức nhân vector | Ba bản ngay, hai bản sau một nhịp | Tính với máy như tính với số |
| Môđun | Tờ phiếu đã đóng dấu | Một bộ quy tắc cho mọi cỗ máy |
| Tích bằng $\mathbf 0$ | Gói hàng thắt nơ | Nhắc rằng không chia được, không có cơ sở |
| Bội của đa thức tối tiểu | Mười nhịp rút còn một | Làm ngắn những phiếu dài |
| Môđun con | Căn phòng mà máy không bước ra | Tháo máy thành từng phần |
| Môđun đẳng cấu | Hai mặt số lắp nhầm chỗ | Nhận ra hai tấm biển là một máy |

## Thử nghĩ xem

1. Trên bàn là máy xoay một phần tư vòng. Phiếu $1+x$ giao gì cho mũi tên $(2,1)$?
2. Vẫn trên máy ấy, hãy rút ngắn phiếu $x^7$. Phiếu này giao gì cho $(1,0)$?
3. Một cỗ máy chuyển con số thứ hai sang mặt số thứ nhất và để mặt số thứ hai về $0$, nên $(a,b)$ thành $(b,0)$. Phiếu $5+3x$ giao gì cho $(4,7)$? Công thức ngắn nào làm rỗng mọi gói hàng ở đây?

::: {.answers}
**Lời giải.** 1. Một bản là $(2,1)$, một bản sau một nhịp là $(-1,2)$. Cộng lại được $(1,3)$. 2. $x^7=(x^2)^3\cdot x$ làm việc như $(-1)^3\cdot x=-x$. Hàng giao là $(0,-1)$. 3. Năm bản là $(20,35)$, ba lần mũi tên sau một nhịp là $3\,(7,0)=(21,0)$. Tổng là $(41,35)$. Sau hai nhịp mọi thứ đều là $\mathbf 0$, nên $x^2$ làm rỗng mọi gói hàng.
:::

## Ghi chú lịch sử

**Thính giả quen tính toán.** Năm 1933, chính quyền Quốc xã đuổi Emmy Noether khỏi trường đại học ở Göttingen vì bà là người Do Thái. Từ tháng 2 năm 1934, mỗi tuần bà giảng một buổi ở Princeton. Trong lá thư ngày 6 tháng 3 năm 1934 gửi Helmut Hasse, bà kể rằng mình đã bắt đầu từ môđun biểu diễn. Bà viết thêm rằng người nghe vốn quen tính toán trên những thứ cụ thể, và cách dạy của bà đã khiến vài người bỏ đi.

*Nguồn: MacTutor History of Mathematics, "Emmy Noether".*

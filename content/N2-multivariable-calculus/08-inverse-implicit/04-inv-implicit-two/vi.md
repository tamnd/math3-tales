---
title: Đi đông chừng này thì lên bắc bao nhiêu?
form: 2
quote: "Xin đừng gửi hình vẽ nữa. Tấm vừa rồi chúng tôi gấp mãi mới nhét lọt hòm thư, giờ nó thành cái mũ."
by: "Nhân viên điện báo, gửi tất cả những người vẽ bản đồ"
---

Trạm điện báo dưới thung lũng gửi được các con số, tính tiền theo từng chữ, nhưng không gửi được một đường cong.

Mà thung lũng lại đang cần một đường cong. Nông dân muốn đào một con mương dẫn nước ở trên cao, vòng quanh đỉnh núi, và con mương thì không được lên dốc hay xuống dốc nhiều. Vì thế họ hỏi xin cô Sevlumma, người vẽ bản đồ, đường mức $1400$ mét, ngay hôm nay, bằng điện báo. Cô Sevlumma kẻ hai cột trên một tờ giấy. Bên trái cô ghi mình ở cách nhà gỗ bao xa về phía đông, tính bằng kilômét. Bên phải cô định ghi khi ấy phải đi lên phía bắc bao xa.

Oliver nhìn bản đồ rồi đọc: "Đông $1$, bắc $0$." Cùng lúc ấy, cô bé Alice đang giữ mép bên kia của bản đồ cũng đọc: "Đông $1$, bắc $1{,}73$." Cô Sevlumma đặt bút chì xuống. Cả hai đều đọc đúng. Vậy gửi số nào xuống thung lũng, và làm sao tả một đường cong cho người chỉ còn chỗ để ghi một số?

## Một quãng về đông, hai quãng lên bắc

![Hình 1. Đường mức 1400 mét chạy quanh đỉnh núi thành một cái vòng. Đường thẳng đứng ở 1 kilômét về đông gặp nó hai lần. Ở đầu phía tây, tại (0; 1), cái vòng chỉ vừa chạm một đường thẳng đứng.](figs/01-vi.svg)

Độ cao của vùng này ta đã biết từ Chương 7. Với $p(t)=3t-t^3$, độ cao là

$$h(x,y)=1200+100\,\bigl(p(x)+p(y)\bigr),$$

tính bằng mét, với $x$ kilômét về phía đông và $y$ kilômét về phía bắc của nhà gỗ. Vậy trên đường mức $1400$ mét ta có $p(x)+p(y)=2$. Chỗ của Oliver, $(1;\ 0)$, có $p(1)=2$ và $p(0)=0$. Chỗ của Alice, $(1;\ \sqrt3)$, cũng có $p(\sqrt3)=3\sqrt3-3\sqrt3=0$.

Alice lập bảng cho cả hai người:

| Về đông | Lên bắc theo Oliver, sườn phía nam | Lên bắc theo Alice, sườn phía bắc |
|---|---|---|
| $0{,}25$ | $0{,}453$ | $1{,}461$ |
| $0{,}5$ | $0{,}211$ | $1{,}617$ |
| $1$ | $0$ | $1{,}732$ |
| $1{,}5$ | $0{,}301$ | $1{,}562$ |

Trong một bảng kê, mỗi câu hỏi chỉ có một câu trả lời. Cái vòng là một đường cong tử tế, nhưng nó không phải một bảng kê, vì đi hết một vòng thì ở mỗi quãng về đông ta qua hai lần.

"Thì mình gửi hai bảng kê," Oliver nói, và nói vậy là có lý. Cậu nhận sườn phía nam, Alice nhận sườn phía bắc. Nhưng phải cắt cái vòng làm đôi ở đâu? Và có phải lúc nào cắt ra cũng xong không?

## Một cái khung quanh một chỗ

Cô Sevlumma đặt lên bản đồ một cái khung nhỏ bằng dây thép, ở chỗ của Oliver, $(1;\ 0)$. Trong khung chỉ thấy một mẩu ngắn của đường mức, và mỗi đường thẳng đứng đi qua khung gặp nó đúng một lần. Trong phạm vi cái khung, mẩu ấy là một bảng kê.

Rồi cô dời khung sang đầu phía tây, $(0;\ 1)$. Ở đây cái vòng quay ngược lại. Bên phải chỗ này, mỗi đường thẳng đứng gặp vòng hai lần, một lần hơi cao hơn, một lần hơi thấp hơn. Bên trái thì chẳng đường thẳng đứng nào gặp nó cả. Cô lấy khung nhỏ hơn, rồi nhỏ hơn nữa. Ở $0{,}01$ về phía đông vẫn có hai chỗ, lên bắc $0{,}898$ và $1{,}098$. Khung nhỏ đến đâu, mẩu ấy cũng không thành bảng kê.

![Hình 2. Hai cái khung trên cùng một vòng. Trong khung bên trái, ở (1; 0), mỗi đường thẳng đứng gặp vòng một lần. Trong khung bên phải, ở (0; 1), nó gặp vòng hai lần hoặc không gặp lần nào.](figs/02-vi.svg)

Nhưng thử hỏi ngược lại xem. Lên bắc chừng này thì đi đông bao nhiêu? Khi ấy đầu phía tây cũng tốt như mọi chỗ khác, vì mỗi đường nằm ngang qua khung gặp vòng đúng một lần. Một mẩu đường cong có thể là bảng kê cho câu hỏi này mà không phải cho câu hỏi kia.

Ngay tại chỗ ấy, có dấu hiệu nào cho biết ta được hỏi câu nào không?

## Đông lấy đi, bắc trả lại

Hãy đứng trên đường mức với một cái ống thăng bằng. Bước một bước về đông, ta ở cao hơn hoặc thấp hơn $1400$ mét. Muốn trở lại đường mức, bước về phía bắc phải bù đúng chừng ấy.

Một bước làm ta lên cao bao nhiêu thì hai độ dốc của Chương 3 cho biết. Ở vùng này chúng là

$$h_x=300\,(1-x^2),\qquad h_y=300\,(1-y^2),$$

tính bằng mét độ cao trên một kilômét. Lấy chỗ có $x=0{,}5$ và $y\approx0{,}211$. Ở đó $h_x=225$ và $h_y\approx287$. Đi $100$ mét về đông thì ta lên cao chừng $22{,}5$ mét. Muốn bỏ đi phần ấy, ta phải đi chừng $78{,}5$ mét về nam, vì $0{,}0785\cdot287\approx22{,}5$.

![Hình 3. Tại chỗ (0,5; 0,211). Đoạn về đông đi lên 22,5 mét, đoạn về nam đi xuống đúng chừng ấy, và gộp hai đoạn lại thì vẫn ở trên đường mức, chỉ sai một chút.](figs/03-vi.svg)

Nói chung, đi $s$ về đông và $k$ về bắc thì giữ nguyên độ cao, trong chừng mực các độ dốc cho biết, nếu $h_x\,s+h_y\,k=0$. Vậy tại đây, bản thân đường mức có độ dốc

$$\frac ks=-\frac{h_x}{h_y}.$$

Ở đây ta chia cho $h_y$, và đó chính là dấu hiệu đang tìm:

| Chỗ | $h_x$ | $h_y$ | Độ dốc của đường mức |
|---|---|---|---|
| $(1;\ 0)$ | $0$ | $300$ | $0$ |
| $(0{,}5;\ 0{,}211)$ | $225$ | khoảng $287$ | khoảng $-0{,}785$ |
| $(0;\ 1)$ | $300$ | $0$ | không có |

Nếu đi về bắc mà độ cao không đổi, thì bước về đông làm lệch bao nhiêu, đi về bắc mấy cũng không bù lại được. Đầu phía tây của cái vòng là như thế.

Với $x=0{,}6$, độ dốc dự đoán $0{,}2115-0{,}0785=0{,}133$. Số đúng là $0{,}140$. Đi $100$ mét về đông thì bảng kê sai $7$ mét, còn đi đoạn ngắn hơn thì đúng hơn nhiều.

## Vì sao có bảng kê

Từ nãy đến giờ ta tính toán với một bảng kê, cứ như đã biết chắc là có nó. Vì sao ở gần một chỗ có $h_y\ne0$, mỗi quãng về đông lại ứng với đúng một quãng lên bắc?

Hãy vẽ một cái khung quanh chỗ $(0{,}5;\ 0{,}211)$, đông từ $0{,}3$ đến $0{,}7$, bắc từ $0$ đến $0{,}45$. Trong khung này $h_y$ luôn dương. Ai đi thẳng về bắc trong khung thì lên dốc suốt dọc đường. Trên cạnh dưới, độ cao nhiều nhất là $1376$ mét. Trên cạnh trên, độ cao ít nhất là $1413$ mét.

Giờ chọn một $x$ bất kỳ trong khung rồi đi từ cạnh dưới thẳng lên cạnh trên. Lúc đầu ta ở thấp hơn $1400$, lúc cuối ở cao hơn. Độ cao không nhảy cóc, nên dọc đường ta có lúc ở đúng $1400$. Và vì chỉ lên mà không xuống, ta gặp nó đúng một lần. Đó là $y$ duy nhất ứng với $x$ ấy.

![Hình 4. Cái khung quanh (0,5; 0,211). Ở dưới, mọi chỗ đều thấp hơn 1400 mét, ở trên, mọi chỗ đều cao hơn. Trên mỗi đường thẳng đứng, ta lên dốc và qua mức 1400 đúng một lần.](figs/04-vi.svg)

Chuyện này chẳng có gì riêng của ngọn núi này. Nếu $h_y$ dương tại một chỗ và thay đổi liên tục thì nó dương trong cả một cái khung quanh chỗ ấy. Nhích lên bắc một chút thì cao hơn $1400$, nhích xuống nam một chút thì thấp hơn, và điều đó còn đúng khi ta xê dịch ít nhiều sang đông hay sang tây. Nếu $h_y$ âm thì ta xuống dốc thay vì lên dốc, mọi chuyện khác vẫn thế.

Vậy là một phương trình giữa $x$ và $y$ giấu trong nó một hàm số, dù chưa ai gỡ được chữ $y$ ra. Hàm số ấy gọi là **hàm ẩn**, còn điều vừa nói về cái khung gọi là **định lý hàm ẩn**. Một độ dốc tại một chỗ quyết định, và lời hứa chỉ có giá trị quanh chỗ ấy.

## Hành tinh và cái đồng hồ

Có nhiều hàm số mà người ta chỉ biết theo cách này. Trên trời có một hàm nổi tiếng. Hành tinh chạy trên một elip, tức là một đường tròn bị ép dẹt, và mặt trời không đứng ở chính giữa. Gần mặt trời thì hành tinh chạy nhanh, ở xa thì chạy chậm. Đồng hồ $x$ của nó bắt đầu từ chỗ gần mặt trời nhất. Để nói hành tinh đang ở đâu, ta vẽ một đường tròn bao quanh elip rồi đẩy hành tinh thẳng ra ngoài cho tới đường tròn ấy, như ở Hình 5. Góc $y$ cho biết nó đã đi được bao nhiêu trên đường tròn. Góc này đo ở tâm đường tròn chứ không đo từ mặt trời. Thời gian và góc liên hệ với nhau qua phương trình Kepler. Nếu mặt trời ở chính giữa đoạn nối tâm với chỗ gần mặt trời nhất thì phương trình là

$$y-\tfrac12\sin y=x.$$

Một vòng là $2\pi$, cho cả góc lẫn đồng hồ. Biết góc thì tính ra giờ ngay. Nhưng nhà thiên văn lại biết giờ và cần tìm góc. Không có công thức nào dùng các hàm quen thuộc mà gỡ được $y$ ra.

Viết $F(x,y)=y-\frac12\sin y-x$. Khi đó $F_y=1-\frac12\cos y$ không bao giờ nhỏ hơn $\frac12$. Vậy $y-\frac12\sin y$ tăng mãi, từ những giá trị thấp nhất đến những giá trị cao nhất, và đi qua mỗi giờ đúng một lần. Lần này bảng kê dùng được cho mọi giờ chứ không chỉ quanh một giờ. Độ dốc của hàm là

$$-\frac{F_x}{F_y}=\frac{1}{1-\frac12\cos y}.$$

Ở gần mặt trời, tại $y=0$, nó bằng $2$, còn ở đầu xa, tại $y=\pi$, nó bằng $\frac23$. Ở đó góc tăng chậm đi ba lần. Từ chỗ gần mặt trời nhất đến đầu xa mất nửa vòng đồng hồ. Chia nửa vòng ấy thành bốn khoảng thời gian bằng nhau thì góc lần lượt tăng chừng $72$, $44$, $34$ và $30$ độ.

![Hình 5. Bên trái: quỹ đạo với hành tinh ở chín thời điểm cách đều nhau, và góc y ở thời điểm 1, đo tại tâm đường tròn nét đứt. Gần mặt trời các chấm thưa ra. Bên phải: góc là hàm số của thời gian.](figs/05-vi.svg)

## Khi độ dốc bằng 0

Nếu $h_y=0$ thì định lý im lặng. Như thế chưa có nghĩa là không có bảng kê. Ba chỗ sau đây cho thấy những gì có thể xảy ra.

- Ở đầu phía tây của cái vòng, đường mức quay ngược lại, và không có bảng kê.
- Phương trình $y^3-x=0$ có $F_y=3y^2=0$ tại $(0;\ 0)$. Thế mà mỗi $x$ vẫn có đúng một $y$, là căn bậc ba. Có điều ở đó nó dựng đứng và không có độ dốc.
- Ở hai đèo của vùng này, trên đường mức $1200$ mét, cả hai độ dốc đều bằng $0$. Hai nhánh cắt nhau ở đó, và câu hỏi nào cũng có hơn một câu trả lời.

![Hình 6. Ba chỗ mà độ dốc về phía bắc bằng 0: đường quay ngược lại, đường dựng đứng, đường tự cắt mình.](figs/06-vi.svg)

Ở trường hợp cuối, hỏi ngược lại cũng không được. Còn nếu ít nhất một trong hai độ dốc khác $0$ thì ở quanh chỗ ấy, ít nhất một trong hai câu hỏi có câu trả lời. Với cái vòng quanh đỉnh núi, chỗ nào cũng được như vậy.

## Con đường đã đi

![Hình 7. Ở đây được hỏi câu nào? Hai độ dốc cho câu trả lời.](figs/07-vi.svg)

::: {.verse}
**Bức điện tín**

| Đông này mấy bắc? STOP. Mong
| Mỗi câu một đáp. STOP. Vòng có hai.
| Xin đừng gửi cả vòng dài,
| Gửi cho từng khúc, kẻo sai lối đào.
|
| Chỗ đường dựng đứng, kéo vào,
| Nửa nam, nửa bắc, nửa nào cũng xong.
| Hai đầu hỏi bắc thì không,
| Quay ra hỏi ngược sang đông, biết liền.
:::

Chiều tối, bốn bức điện đi xuống thung lũng: một bảng kê cho sườn nam, một cho sườn bắc, và hai bảng ngắn cho hai đầu, với câu hỏi đảo ngược lại. Người nhân viên điện báo dùng ghim nối chúng lại với nhau.

Trong lúc chờ thung lũng trả lời, Oliver tìm thấy một cái vòng đồng để treo rèm và thả nó vào quả địa cầu nhỏ trên kệ. Nó mắc lại ở đó, nằm nghiêng, chạm vào quả cầu suốt một vòng. Muốn tả một chỗ trên vòng thì cần ba số: đông, bắc và cao. Nhưng chỗ ấy phải theo hai điều kiện: nằm trên quả cầu, và nằm trong mặt phẳng của cái vòng. Nếu chỉ cho bạn biết số thứ nhất, bạn có biết được hai số kia không?

## Bí mật toán học

> **Định lý hàm ẩn cho hai biến:** cho $F$ thuộc lớp $C^1$ trên một tập mở của mặt phẳng, $F(a,b)=0$ và $F_y(a,b)\ne0$. Khi đó có khoảng mở $I$ chứa $a$, khoảng mở $J$ chứa $b$ và hàm số $\varphi\colon I\to J$ thuộc lớp $C^1$, sao cho với mọi $x$ thuộc $I$ và $y$ thuộc $J$: $F(x,y)=0$ khi và chỉ khi $y=\varphi(x)$.
>
> **Độ dốc của nó:** $\varphi'(x)=-\dfrac{F_x(x,\varphi(x))}{F_y(x,\varphi(x))}$.
>
> **Hỏi ngược lại:** nếu $F_x(a,b)\ne0$ thì ở gần $(a,b)$ đường cong là một hàm số $x=\psi(y)$.

$F_x$ và $F_y$ là các đạo hàm riêng. Với đường mức, ta lấy $F=h-1400$. Cái khung trong truyện là $I\times J$, và hàm số $\varphi$ là bảng kê. Công thức độ dốc suy ra từ quy tắc đạo hàm của hàm hợp, một khi đã biết $\varphi$ có độ dốc: $F(x,\varphi(x))$ luôn bằng $0$ nên đạo hàm của nó, $F_x+F_y\,\varphi'$, cũng bằng $0$. Còn việc $\varphi$ có độ dốc thì nhìn như ở Hình 3. Giữa hai chỗ trên đường cong, đoạn $s$ và đoạn $k$ thỏa mãn chính xác $\frac ks=-\frac{F_x}{F_y}$, với các độ dốc lấy tại một chỗ nào đó ở giữa chúng (định lý giá trị trung bình ở Chương 5). Khi hai chỗ tiến sát vào nhau, các độ dốc ấy tiến đến độ dốc tại chính chỗ đang xét.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bảng kê chỉ quanh đây | Cái khung dây thép trên vòng | Biến một mẩu đường cong thành hàm số |
| $F_y\ne0$ | Đi về bắc thì chỉ có lên dốc | Biết rằng mỗi $x$ có đúng một $y$ |
| Độ dốc $-\frac{F_x}{F_y}$ | Đông lấy đi, bắc trả lại | Tìm độ dốc mà không cần công thức của $y$ |
| $F_y=0$, $F_x\ne0$ | Đầu phía tây của cái vòng | Biết lúc nào phải hỏi ngược lại |
| Cả hai độ dốc bằng $0$ | Cái đèo | Coi chừng: đường cong có thể tự cắt mình |

## Thử nghĩ xem

1. Trên đường tròn $x^2+y^2=1$ có điểm $(0{,}6;\ 0{,}8)$. Độ dốc của đường tròn ở đó là bao nhiêu? Hãy đoán $y$ khi $x=0{,}7$ rồi so với số đúng.
2. Phương trình $x^2y+y^3=2$ đúng tại $(1;\ 1)$. Độ dốc ở đó là bao nhiêu, và khi $x=1{,}1$ thì $y$ khoảng bao nhiêu? Có $x$ nào không có $y$ hoặc có nhiều $y$ không?
3. Phương trình $x^3+y^3=3xy$ cho một đường cong có một cái khuyên đi qua $(0;\ 0)$. Độ dốc của nó tại $(\frac32;\ \frac32)$ là bao nhiêu? Hai độ dốc của $F$ tại $(0;\ 0)$ nói gì?

::: {.answers}
**Lời giải.** 1. Độ dốc là $-\frac{2\cdot0{,}6}{2\cdot0{,}8}=-0{,}75$. Nó đoán $0{,}725$, còn số đúng là $\sqrt{0{,}51}\approx0{,}714$. 2. $F_x=2xy=2$ và $F_y=x^2+3y^2=4$, nên độ dốc là $-\frac12$ và $y\approx0{,}95$. Chính xác hơn là $0{,}9482$. Mỗi $x$ có đúng một $y$, vì $y^3+x^2y$ tăng theo $y$ từ những giá trị thấp nhất đến những giá trị cao nhất. 3. Độ dốc là $-1$, vì với $F=x^3+y^3-3xy$ thì ở đó $F_x=F_y=\frac94$. Tại $(0;\ 0)$ cả hai đều bằng $0$, và định lý không nói gì. Ở đó đường cong tự cắt mình.
:::

## Ghi chú lịch sử

**Chiếc lá hóa thành bông hoa.** Năm 1638, René Descartes bàn về đường cong mà ngày nay ta viết là $x^3+y^3=3axy$. Đó chính là đường cong trong câu hỏi thứ ba. Ông tìm ra hình dạng đúng ở phần $x$ và $y$ đều dương: một chiếc lá có cuống ở chính giữa. Nhưng ông tưởng rằng chiếc lá ấy lặp lại trong cả bốn góc, như bốn cánh của một bông hoa. Bài toán tìm tiếp tuyến của nó được đặt ra cho Roberval, và ông này cũng nhìn thấy một bông hoa, hoa nhài. Riêng về tiếp tuyến thì chiếc lá chẳng làm khó ta: hai độ dốc và một phép chia là đủ ở mọi chỗ, trừ chỗ đường cong tự cắt mình.

*Nguồn: "Folium of Descartes", Famous Curves Index, MacTutor.*

---
title: Nhân đôi cả ngọn núi
form: 2
quote: "Chúng tôi rất thích ngọn núi năm ngoái. Xin gửi lại đúng ngọn ấy, nhưng cho núi hơn một chút."
by: "Một khách hàng của xưởng ở ga trên"
---

Trong thư, người ta đặt lại đúng ngọn núi năm ngoái, chỉ xin rộng gấp đôi.

Mùa đông, khi cáp treo nghỉ chạy, bác giữ cáp làm núi. Bác làm bằng gỗ và thạch cao, cho trường học và cho các tủ kính cửa hàng. Mô hình năm ngoái là một con đèo nơi ba sống núi và ba thung lũng gặp nhau, đặt trên một tấm ván tròn rộng 60 xentimét. Độ cao của mô hình theo một công thức, và vị khách muốn có đúng công thức ấy lần nữa, trên một tấm ván rộng 120 xentimét. Oliver đang phụ việc cho bác, tiền công mỗi ngày một cốc ca cao. Cậu đặt mua thạch cao gấp đôi năm ngoái. Dùng hết chỗ thạch cao ấy, ngọn núi mới chỉ bắt đầu nhú lên. Đến khi làm xong thì núi không chui lọt cửa nữa.

Giữ nguyên công thức mà nhân đôi tấm ván thì ngọn núi cao lên gấp mấy lần?

![Hình 1. Mô hình mới và cái cửa cũ. Mô hình năm ngoái đứng trên kệ.](figs/01-vi.svg)

## Mỗi hạng tử có ba độ dài

Ta đo từ giữa tấm ván, chỗ các sống núi và thung lũng gặp nhau. Một điểm nằm cách đó $x$ đơn vị về phía đông và $y$ đơn vị về phía bắc, mỗi đơn vị là 10 xentimét. Công thức của con đèo là

$$z=x^3-3xy^2,$$

trong đó $z$ là độ cao, tính bằng xentimét. Chỗ nào $z$ nhỏ hơn 0 thì chỗ ấy nằm trong thung lũng, thấp hơn điểm giữa. Tại $(2;\ 1)$ ta được $8-6=2$ xentimét.

![Hình 2. Mô hình cũ, nhìn từ bên cạnh và trên bản đồ có đường mức. Nhìn từ phía tây thì phía bắc ở bên trái. Số ghi ở mỗi đường là độ cao. Điểm (2; 1) nằm trên đường mức 2.](figs/02-vi.svg)

Oliver đi theo đường thẳng từ điểm giữa qua $(2;\ 1)$. Một đường như thế, bắt đầu từ điểm giữa và kéo dài mãi, gọi là một tia. Cậu lấy những điểm xa bằng một nửa, xa gấp đôi và xa gấp ba.

| Xa gấp mấy lần | Điểm | Độ cao $z$ | Cao gấp mấy lần |
|---:|---|---:|---:|
| $\frac12$ | $(1;\ \frac12)$ | $\frac14$ | $\frac18$ |
| 1 | $(2;\ 1)$ | 2 | 1 |
| 2 | $(4;\ 2)$ | 16 | 8 |
| 3 | $(6;\ 3)$ | 54 | 27 |

Đó là $2\cdot2\cdot2=8$ và $3\cdot3\cdot3=27$, và ta thấy được vì sao. Trong $x^3$ có ba độ dài nhân với nhau, trong $3xy^2$ cũng có ba, một lần $x$ và hai lần $y$. Nếu mỗi độ dài dài gấp $t$ lần thì mỗi hạng tử lớn gấp $t\cdot t\cdot t$ lần, và hiệu của chúng cũng vậy. Điều đó đúng trên mọi tia, và công thức còn dùng được cả bên ngoài mép ván. Trên tấm ván cũ, chỗ cao nhất của sống núi phía đông là $(3;\ 0)$, cao hơn điểm giữa 27 xentimét. Trên tấm ván mới, chỗ ấy là $(6;\ 0)$, và $6\cdot6\cdot6=216$ xentimét là hơn hai mét. Ở mép ván, hai sống núi kia cũng cao đúng như vậy, và các thung lũng cũng sâu xuống chừng ấy.

Hàm số có quy luật như thế gọi là **hàm thuần nhất**. **Bậc** của hàm là số $k$ sao cho

$$f(tx;\ ty)=t^k f(x;\ y)\quad\text{với mọi }t>0.$$

Ở đây bậc cho biết có bao nhiêu độ dài nhân với nhau. Mô hình của bác giữ cáp có bậc 3.

## Xa thêm một phần trăm

Bác giữ cáp cần biết độ dốc của mô hình, vì chỗ nào dốc quá thì thạch cao trượt xuống. Tại $(2;\ 1)$, độ dốc về phía đông là $3x^2-3y^2=12-3=9$, về phía bắc là $-6xy=-12$, vậy gradient ở đó là $(9;\ -12)$.

Oliver đi xa thêm một phần trăm trên tia của mình, từ $(2;\ 1)$ đến $(2{,}02;\ 1{,}01)$. Theo 5.1, mỗi hướng góp một phần: $9\cdot0{,}02-12\cdot0{,}01=0{,}18-0{,}12=0{,}06$. So với độ cao 2, đó là 3 phần trăm. Độ cao thật ở đó là $2\cdot1{,}01^3=2{,}060602$. Vậy xa thêm một phần trăm thì cao thêm khoảng ba phần trăm.

Đằng sau chuyện này là một tính chất của mọi hàm thuần nhất. Ta xuất phát từ điểm giữa lúc $t=0$ và đi ra xa dọc theo một tia, sao cho ở thời điểm $t$ ta đứng tại $(tx;\ ty)$. Cứ mỗi đơn vị thời gian, ta đi thêm $x$ về phía đông và $y$ về phía bắc, vậy vận tốc của ta chính là vector $(x;\ y)$, cùng hai số với điểm ta đứng lúc $t=1$. Vào lúc ấy có hai cách nói độ cao đang tăng nhanh đến đâu:

- Theo quy tắc đạo hàm của hàm hợp, đó là độ dốc về phía đông nhân $x$ cộng độ dốc về phía bắc nhân $y$. Ở đây là $9\cdot2-12\cdot1=6$.
- Theo bậc, độ cao bằng $t^3$ nhân 2, và lúc $t=1$ độ cao tăng $3\cdot2=6$ trên mỗi đơn vị thời gian.

Cả hai cùng nói về một chuyến đi nên phải bằng nhau. Đó là **đẳng thức Euler** cho hàm thuần nhất: tích vô hướng của vector vị trí với gradient bằng bậc nhân với độ cao.

$$x\,\frac{\partial f}{\partial x}+y\,\frac{\partial f}{\partial y}=k\,f(x;\ y)$$

![Hình 3. Độ cao dọc theo tia qua (2; 1). Lúc t = 1, độ cao là 2 và độ dốc là 6, gấp ba lần.](figs/03-vi.svg)

Alice thử ngay. Cô bé lấy tay che các độ cao và chỉ hỏi bác giữ cáp độ dốc tại $(1;\ 2)$. Chúng là $3-12=-9$ và $-12$. Vậy $1\cdot(-9)+2\cdot(-12)=-33$, chia ba được $-11$. Dưới bàn tay cô ghi $1-12=-11$. Vậy chỉ cần biết bậc và độ dốc tại một điểm, cô đã tính được thung lũng ở đó sâu bao nhiêu.

::: {.verse}
**Bài vè của bác giữ cáp**

| Đi xa chỉ gấp hai lần,
| Mà lên gấp tám, đôi chân rã rời.
| Chẳng cần leo tới lưng trời,
| Cứ xem độ dốc ở nơi chân mình.
| Nhân từng đôi, cộng phân minh,
| Chia ba, cao thấp hiện hình rõ ngay.
:::

## Chiều ngược lại

Có ngọn núi nào thỏa mãn đẳng thức Euler mà lại không thuần nhất không? Giả sử ta chỉ biết rằng tại mọi điểm, tích vô hướng của vector vị trí với gradient bằng 3 lần độ cao. Ta lại đi như trước: ở thời điểm $t$ ta đứng tại $(tx;\ ty)$, và vận tốc là $(x;\ y)$. Gọi $h$ là độ cao ở đó, $a$ và $b$ là độ dốc ở đó về phía đông và về phía bắc.

- Quy tắc đạo hàm của hàm hợp cho tốc độ của $h$, đó là $a\cdot x+b\cdot y$.
- Đẳng thức tại điểm $(tx;\ ty)$ nói rằng $tx\cdot a+ty\cdot b=3h$. Vế trái là $t\cdot(a x+b y)$, tức là $t$ nhân với tốc độ của $h$.

Vậy tốc độ của $h$ là $\frac{3h}{t}$.

Bây giờ ta nhìn thương $\frac{h}{t^3}$. Theo quy tắc đạo hàm của thương, tốc độ của thương ấy là

$$\frac{\frac{3h}{t}\cdot t^3-h\cdot3t^2}{t^6}=\frac{3ht^2-3ht^2}{t^6}=0.$$

Một số có tốc độ luôn bằng 0 thì đứng yên. Vậy $\frac{h}{t^3}$ là cùng một số suốt dọc tia, chính là độ cao lúc $t=1$, và $h$ bằng $t^3$ nhân độ cao ấy. Mô hình thuần nhất bậc 3. Thay 3 bằng $k$ thì lập luận vẫn y như vậy. Thế là đẳng thức Euler đúng khắp nơi khi và chỉ khi hàm thuần nhất, với điều kiện hàm khả vi và con đường dọc theo tia không ra khỏi miền.

## Những ngọn núi bậc khác

Trên kệ còn nhiều mô hình khác. Với mỗi mô hình, Oliver đọc độ cao tại $(3;\ 4)$ và tại điểm gấp đôi $(6;\ 8)$.

| Công thức | Tại $(3;\ 4)$ | Tại $(6;\ 8)$ | Bậc |
|---|---:|---:|---|
| khoảng cách $\sqrt{x^2+y^2}$ | 5 | 10 | 1 |
| $xy$ | 12 | 48 | 2 |
| $\frac xy$ với $y>0$ | $\frac34$ | $\frac34$ | 0 |
| một chia cho khoảng cách | $\frac15$ | $\frac1{10}$ | $-1$ |
| $x^2+y$ | 13 | 44 | không có |

Hai điểm chưa chứng minh được bậc. Muốn chắc, ta đặt $tx$ và $ty$ vào công thức rồi đếm xem đưa ra ngoài được mấy thừa số $t$:

- Với một tích, ta cộng số độ dài. Vậy $xy$ có bậc $1+1=2$.
- Với một thương, ta trừ đi số độ dài ở mẫu. Vậy $\frac xy$ có bậc $1-1=0$, còn một chia cho khoảng cách có bậc $0-1=-1$.
- Căn bậc hai thì lấy một nửa. Trong dấu căn, $x^2+y^2$ lớn gấp $t^2$ lần, nên căn lớn gấp $t$ lần, và bậc là $2:2=1$.

Trong $x^2+y$, một hạng tử có hai độ dài còn hạng tử kia chỉ có một. Vì vậy tại $(1;\ 0)$, đi xa gấp đôi thì cao gấp 4, còn tại $(0;\ 1)$ chỉ cao gấp đôi, và không bậc nào hợp với cả hai.

Bậc 0 nghĩa là đi dọc một tia thì độ cao không đổi. Đẳng thức Euler nói cùng điều ấy bằng mũi tên: tích vô hướng của vector vị trí với gradient bằng 0, vậy gradient vuông góc với tia.

![Hình 4. Hai bản đồ với các mũi tên gradient. Bên trái là khoảng cách, bậc 1: mọi mũi tên dài bằng nhau. Bên phải là x chia y, bậc 0: đường mức là các tia, và mũi tên vuông góc với tia. Trên một tia, khoảng cách đến điểm giữa giảm một nửa thì mũi tên dài gấp đôi.](figs/04-vi.svg)

Còn độ dốc trên tấm ván gấp đôi thì sao? Tại $(4;\ 2)$, gradient là $(48-12;\ -48)=(36;\ -48)$, dài gấp 4 lần so với tại $(2;\ 1)$ và cùng hướng. Đó là vì độ cao lớn gấp 8 lần mà quãng đường chỉ dài gấp đôi, và $8:2=4$. Nói chung, độ dốc của một hàm bậc $k$ có bậc $k-1$. Vì thế các mũi tên bên phải Hình 4 có bậc $-1$. Cũng vì thế, trên mô hình lớn thạch cao dễ trượt hơn.

![Hình 5. Bản đồ của tấm ván mới. Ra xa gấp đôi thì gradient dài gấp bốn. Cả hai mũi tên được vẽ bằng một phần mười độ dài thật.](figs/05-vi.svg)

## Mười hai bánh phô mai

Mùa hè, bác giữ cáp làm phô mai chung với một người láng giềng. Bác góp người làm, ông láng giềng góp dê. Với $H$ người làm và $G$ con dê, mỗi ngày họ làm được $H^{\frac23}G^{\frac13}$ bánh phô mai, ít ra sổ sách của họ ghi như thế. Với 8 người và 27 con dê thì được $4\cdot3=12$ bánh. Bậc là $\frac23+\frac13=1$: gấp đôi người và gấp đôi dê thì phô mai cũng gấp đôi.

Chia 12 bánh ấy thế nào cho phải? Ông láng giềng đề nghị chia theo độ dốc. Thêm một người thì được thêm xấp xỉ bao nhiêu phô mai, mỗi người nhận bấy nhiêu. Với dê cũng vậy. Với người làm, độ dốc là $\frac23\cdot\frac{12}{8}=1$ bánh. Thật ra người thứ chín chỉ làm thêm được khoảng $0{,}98$ bánh. Với dê, độ dốc là $\frac13\cdot\frac{12}{27}=\frac4{27}$ bánh. Phần của dê thì ông láng giềng giữ, rồi trả cho dê bằng cỏ khô.

| | Bao nhiêu | Mỗi phần, tính bằng bánh | Tất cả |
|---|---:|---:|---:|
| người làm | 8 | 1 | 8 |
| dê | 27 | $\frac4{27}$ | 4 |
| cộng lại | | | 12 |

Không thừa cũng không thiếu. Đó là đẳng thức Euler với bậc 1: số lượng nhân độ dốc rồi cộng lại thì bằng đúng một lần tổng số. Nếu bậc là 2, các phần cộng lại sẽ thành 24 bánh trong khi cả ngày chỉ có 12. Còn chia như vậy có công bằng không lại là câu hỏi khác, đẳng thức không trả lời được.

![Hình 6. Mười hai bánh phô mai chia theo độ dốc: 8 bánh cho người làm và 4 bánh cho dê.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ tấm ván gấp đôi đến bánh phô mai.](figs/07-vi.svg)

Bác giữ cáp viết cho vị khách rằng núi đã xong, và phải chở ra bằng cổng lớn của cáp treo. Lúc lau thạch cao trên tấm ván lớn, Alice thấy những nét vẽ lạ. Người chủ trước đã vẽ lên đó các vòng tròn và các tia, rồi gọi tên mỗi điểm bằng một khoảng cách và một góc quay. Với người gọi tên các điểm theo cách ấy, độ dốc của ngọn núi trông ra sao?

## Bí mật toán học

> **Thuần nhất bậc $k$.** $f(t\mathbf x)=t^kf(\mathbf x)$ với mọi điểm $\mathbf x$ của miền và mọi $t>0$. Miền đã chứa một điểm thì phải chứa trọn cả tia qua điểm ấy.
>
> **Đẳng thức Euler.** Cho $f$ khả vi trên một miền mở như thế. Khi đó $f$ thuần nhất bậc $k$ khi và chỉ khi tại mọi điểm
> $$\mathbf x\cdot\nabla f(\mathbf x)=x_1\frac{\partial f}{\partial x_1}+\dots+x_n\frac{\partial f}{\partial x_n}=k\,f(\mathbf x).$$
>
> **Độ dốc.** Khi đó mỗi đạo hàm riêng là hàm thuần nhất bậc $k-1$:
> $$\frac{\partial f}{\partial x_i}(t\mathbf x)=t^{k-1}\,\frac{\partial f}{\partial x_i}(\mathbf x).$$

Điểm $\mathbf x$ có $n$ số $x_1,\dots,x_n$. Với mô hình thì có hai số, $x$ và $y$, và gradient $\nabla f$ gom các độ dốc lại. Tia qua $\mathbf x$ gồm mọi điểm $t\mathbf x$ với $t>0$. Bậc $k$ cũng có thể là 0, số âm hay phân số. Với công thức $\frac xy$, miền là nửa bản đồ có $y>0$, còn với một chia cho khoảng cách, miền là cả bản đồ trừ điểm giữa.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Thuần nhất bậc $k$ | Ván rộng gấp đôi, đèo cao gấp 8 | Biết cả tia từ một điểm |
| Đẳng thức Euler | $9\cdot2-12\cdot1=3\cdot2$ | Tìm độ cao từ độ dốc |
| Lý do | Đi ra xa dọc theo tia, nhìn lúc $t=1$ | Dùng quy tắc hàm hợp với vận tốc là vector vị trí |
| Chiều ngược lại | $\frac{h}{t^3}$ có tốc độ 0 | Nhận ra hàm thuần nhất qua độ dốc |
| Độ dốc có bậc $k-1$ | $8:2=4$ | Biết ngọn núi gấp đôi dốc thế nào |
| Bậc 1 | 12 bánh phô mai, 8 và 4 | Chia không thừa không thiếu |

## Thử nghĩ xem

1. Cho $f(x;\ y)=3x^2+xy$. Hàm này có bậc mấy? Hãy kiểm tra đẳng thức Euler tại $(1;\ 4)$.
2. Một hàm thuần nhất bậc 2 có độ dốc tại $(2;\ 3)$ là 5 và 4. Giá trị của hàm ở đó là bao nhiêu?
3. Hàm $x^3-3xy^2+1$ có thuần nhất không?

::: {.answers}
**Lời giải.** 1. Mỗi hạng tử có hai độ dài, vậy bậc là 2. Tại $(1;\ 4)$ các độ dốc là $6x+y=10$ và $x=1$. Vậy $1\cdot10+4\cdot1=14$, và $2f=2\cdot(3+4)=14$. 2. $2\cdot5+3\cdot4=22$ là hai lần giá trị, vậy giá trị là 11. 3. Không. Tại $(0;\ 0)$ hàm bằng 1, mà nhân đôi thì điểm này vẫn ở nguyên chỗ cũ. Vậy chỉ có thể là bậc 0. Nhưng tại $(1;\ 0)$ hàm bằng 2, còn tại $(2;\ 0)$ bằng 9.
:::

## Ghi chú lịch sử

**Một tính chất đáng nhớ.** Trong cuốn sách giáo khoa về phép tính vi phân năm 1755, Leonhard Euler xét những hàm mà mọi hạng tử có cùng "số chiều", theo cách gọi của ông. Ông thấy rằng nếu thay các số gia nhỏ $dx$ và $dy$ bằng chính $x$ và $y$ thì được lại hàm ban đầu nhân với số chiều ấy. Một ví dụ của ông là $\sqrt{x^2+y^2}$ với số chiều 1. Ông cho phép cả số chiều âm, và nói rằng tính chất này đáng được ghi nhớ kỹ.

*Nguồn: Leonhard Euler, Foundations of Differential Calculus, phần I, chương 7, các mục 222 đến 225, Ian Bruce dịch sang tiếng Anh.*

**Trại phô mai của cả một nước.** Năm 1928, Charles Cobb và Paul Douglas tìm một công thức cho sản lượng của các nhà máy Mỹ từ năm 1899 đến năm 1922. Họ lấy số lao động lũy thừa $\frac34$, số máy móc lũy thừa $\frac14$, và đặt thừa số $1{,}01$ ở trước. Họ nêu rõ một đặc điểm: công thức thuần nhất bậc một, tức là lao động và vốn cùng tăng $m$ lần thì sản lượng cũng tăng $m$ lần.

*Nguồn: Charles W. Cobb và Paul H. Douglas, "A Theory of Production", American Economic Review 18 (1928), trang 139 đến 165.*

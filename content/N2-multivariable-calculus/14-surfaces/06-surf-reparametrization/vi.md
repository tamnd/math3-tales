---
title: Thợ may khác, vẫn chiếc lều ấy
form: 2
quote: "Thước của tôi đúng. Chỉ có cái lều là cứ đổi cỡ mỗi lần bà ấy đo."
by: "Ông thợ may thứ hai, trong bữa sáng"
---

Trên bàn ăn sáng có hai cuốn sổ, và hầu như chẳng con số nào trong hai cuốn giống nhau.

Một cuốn là của bà Nell. Cuốn kia là của ông thợ may tới lúc đêm. Cả hai đều viết về đúng một chiếc lều tròn, và đều có một dòng cho miếng vá, chỗ cách cột $2$ mét về đông và $2$ mét về bắc. Trong sổ của bà Nell, cây sào ở đó dài $3$ mét. Trong sổ của ông, cây sào dài $8{,}49$ mét. Ông ngắm cây sào của bà Nell rồi hỏi có phải que xiên ô liu không.

Mà bà Nell thì đã trả tiền $64{,}1$ mét vuông vải dựa vào chính những cây sào ấy, và trưa nay tiệc đã bắt đầu. Vậy là phải đặt hai cuốn sổ cạnh nhau mà đọc.

Ông thợ may không dùng ô vuông. Sợi xanh dương của ông chạy thành vòng tròn quanh cột, sợi cam chạy thẳng từ đỉnh xuống. Với ông, địa chỉ của một chỗ gồm khoảng cách $s$ tới cột, đo trên mặt cỏ, và góc quay $t$, tính từ phía đông. Đó là cách ghi địa chỉ thứ hai ở Chương 11. Trong sổ của ông, chỗ ấy có tọa độ

$$\tilde{\mathbf r}(s;t)=\bigl(s\cos t;\ s\sin t;\ 4{,}5-\tfrac12s^2\bigr).$$

Dấu ngã trên chữ $\mathbf r$ chỉ có nghĩa là "sổ của ông". Miếng vá có địa chỉ $s=\sqrt8\approx2{,}83$ và $t=\frac\pi4$, tức $45°$. Mỗi sợi trong hai sợi của ông cho một vận tốc, và tích có hướng của hai vận tốc ấy bằng $s$ nhân với $(s\cos t;s\sin t;1)$. Ở miếng vá, đó là $2{,}83$ nhân với $(2;2;1)$.

![Hình 1. Cùng một chiếc lều trong hai cuốn sổ. Bên trái là các sợi của bà Nell, bên phải là của ông thợ may. Ở miếng vá, sào của ông chỉ cùng hướng với sào của bà và dài gấp 2,83 lần. Cả hai sào được vẽ bằng một phần ba độ dài.](figs/01-vi.svg)

Vậy sào của ông đứng cùng một đường với sào của bà Nell. Tất nhiên là thế, vì cả hai cây cùng vuông góc với một tấm vải, ở cùng một chỗ. Chỉ khác độ dài.

## Người đếm bằng bước dài hơn

Alice muốn bắt đầu với một cuốn sổ gần giống sổ của bà Nell. Giả sử có người lười, đi về đông cứ hai sợi xanh dương mới đếm một. Khi ấy số $1$ của người đó là số $2$ của bà Nell, và miếng vá có địa chỉ $(1;2)$. Số thứ nhất thêm một thì người đó đi về đông hai mét chứ chẳng phải một. Vậy mũi tên thứ nhất dài gấp đôi, $(2;0;-4)$, và cây sào ở miếng vá là $(4;4;2)$, dài $6$.

Thế là có gấp đôi vải sao? Không. Tấm ván dựng trên hai mũi tên của người đó phủ lên $2$ mét vuông cỏ, tấm ván của bà Nell phủ lên $1$. Vải gấp đôi, nhưng đất cũng gấp đôi. Chỉ riêng độ dài cây sào thì nói được rất ít. Phải hỏi thêm tấm ván của cây sào ấy phủ lên bao nhiêu đất.

| Sổ | Độ dài sào ở miếng vá | Đất dưới tấm ván, m² | Độ dài chia cho đất |
|---|---:|---:|---:|
| bà Nell | $3$ | $1$ | $3$ |
| hai sợi xanh dương tính một | $6$ | $2$ | $3$ |
| ông thợ may | $8{,}49$ | $2{,}83$ | $3$ |

Mảnh đất ở dòng cuối không phải là hình vuông có cạnh như của bà Nell. Nếu $s$ thêm một, ông đi ra xa cột một mét. Nếu góc quay $t$ thêm một (cả vòng là $2\pi$), ông đi dọc theo vòng tròn, mà vòng tròn qua miếng vá cách cột $2{,}83$ mét, nên bước ấy dài $2{,}83$ mét. Nhìn từ trên xuống, hai mũi tên của ông dựng nên một hình chữ nhật có cạnh $1$ và $2{,}83$.

![Hình 2. Ba mảnh đất ứng với miếng vá, nhìn từ trên xuống, vẽ cùng tỷ lệ. Mảnh nào cũng có một góc ở miếng vá và hai cạnh là hai mũi tên của cuốn sổ.](figs/02-vi.svg)

Cuốn sổ nào, chỗ nào cũng khớp như thế chăng? Một bước trong cuốn sổ khác bao giờ cũng pha từ các bước trong sổ của bà Nell. Gọi mũi tên thứ nhất là $a\,\mathbf r_u+b\,\mathbf r_v$ và mũi tên thứ hai là $c\,\mathbf r_u+d\,\mathbf r_v$. Đó là quy tắc đạo hàm của hàm hợp ở Chương 5: $a$ và $b$ cho biết hai con số của bà Nell tăng nhanh tới đâu khi số thứ nhất của người kia tăng. Giờ lấy tích có hướng của hai mũi tên. Tích có hướng của hai tổng cũng nhân ra từng số hạng được, như khi bỏ ngoặc, chỉ phải giữ đúng thứ tự hai mũi tên. Một mũi tên đi với chính mình thì làm ra tấm ván không có diện tích, nên $\mathbf r_u\times\mathbf r_u$ và $\mathbf r_v\times\mathbf r_v$ đều bằng vector $\mathbf 0$. Còn lại hai tích, và tích thứ hai có thứ tự ngược, nên phải thêm dấu trừ:

$$\tilde{\mathbf r}_s\times\tilde{\mathbf r}_t=(ad-bc)\,(\mathbf r_u\times\mathbf r_v).$$

Ở miếng vá, $a$ và $b$ đều khoảng $0{,}71$, còn $c=-2$ và $d=2$. Vậy $ad-bc=0{,}71\cdot2+0{,}71\cdot2$, tức $2{,}83$ nếu chưa làm tròn. Đó chính là con số ta đã gặp ở Chương 11, **định thức Jacobi** của phép đổi từ số của ông sang số của bà. Độ lớn của số này là phần đất dưới tấm ván của ông, đếm bằng ô vuông của bà Nell. Đổi cách đánh số như vậy trên cùng một mặt thì gọi là **đổi tham số**, nói nôm na là một cuốn sổ khác cho cùng một chiếc lều.

## Ba vòng trong hai cuốn sổ

Giờ tới cả tờ hóa đơn. Hôm thứ tư bà Nell chia mặt đất thành ba vòng. Trong sổ của ông thợ may, tấm vải phẳng là một hình chữ nhật, một cạnh dài $3$, cạnh kia là cả một vòng quay, và mỗi vòng đất là một dải của hình chữ nhật ấy. Ba dải to bằng nhau, $1\cdot2\pi\approx6{,}28$.

![Hình 3. Bên trái là tấm vải phẳng của ông thợ may với ba dải, bên phải là mặt đất. Ba mảnh tô đậm bằng nhau trên vải của ông, còn trên mặt đất thì càng xa cột càng to.](figs/03-vi.svg)

Lấy cây sào ở giữa mỗi vòng, hai cuốn sổ cho biết:

| Vòng | Bà Nell: đất nhân sào | Ông thợ may: dải nhân sào | Vải, m² |
|---|---:|---:|---:|
| $0$ tới $1$ | $3{,}14\cdot1{,}118$ | $6{,}28\cdot0{,}559$ | $3{,}51$ |
| $1$ tới $2$ | $9{,}42\cdot1{,}803$ | $6{,}28\cdot2{,}704$ | $16{,}99$ |
| $2$ tới $3$ | $15{,}71\cdot2{,}693$ | $6{,}28\cdot6{,}731$ | $42{,}29$ |

![Hình 4. Mỗi vòng vẽ thành hai hình chữ nhật: đáy là vải phẳng, chiều cao là cây sào. Hai hình đặt cạnh nhau trông khác hẳn mà diện tích bằng nhau.](figs/04-vi.svg)

Lạ nhất là vòng trong cùng. Ở đó sào của ông lại ngắn hơn sào của bà Nell, vì gần cột thì quay cả vòng cũng chỉ đi qua rất ít cỏ. Ở các vòng ngoài sào của ông dài hơn, và chỉ ở chỗ cách cột đúng $1$ mét hai cây sào mới dài bằng nhau. Dải vải của ông thừa ra bao nhiêu lần thì cây sào lại ngắn đi bấy nhiêu lần.

Khi các vòng mịn dần, cả hai tổng trở thành tích phân, và định lý đổi biến ở Chương 11 bảo rằng hai tích phân ấy bằng nhau: thừa số $|ad-bc|$ có sẵn trong cây sào của ông đúng là thừa số mà định lý đòi. Vậy cả hai người thợ đều được $64{,}1$. Với nước trong cánh buồm ướt cũng thế, vì độ ướt là của từng chỗ trên vải, và cuốn sổ nào cũng ghi cùng một số.

::: {.verse}
**Hai cuốn sổ**

| Người đo từng mảnh cỏ vuông,
| Người theo vòng chỉ, theo đường dọc xuôi.
| Mỗi người cộng mãi một hồi,
| Tới khi đọc số, cả đôi giống nhau.
| Ai sai, ai đúng từ đầu?
| Cả hai cùng đúng, lều đâu đổi gì.
:::

## Một trăm năm mươi cái nhãn

Trong ba trăm cái nhãn còn một nửa chưa khâu, và Oliver được giao khâu theo sổ của ông thợ may. Cuốn sổ bị đổ súp vào, nên trước hết cậu chép lại một bản sạch. Cậu thấy góc quay nghe hay hơn khoảng cách, thế là cậu viết góc quay lên trước. Rồi cậu khâu. Mười một giờ, Alice đi tìm những cái nhãn NGOÀI trên chiếc lều tròn, và thấy cả một trăm năm mươi cái nằm bên trong.

Các con số trong bản chép đều đúng. Nhưng tích có hướng phụ thuộc vào thứ tự. Khi các ngón của bàn tay phải cong từ sợi chạy xuống sang vòng tròn, ngón cái chỉ ra ngoài lều. Trong bản chép, vòng tròn đứng trước, nên các ngón phải cong theo chiều ngược lại, và ngón cái chỉ vào trong lều. Trong công thức, $a$ và $b$ đổi chỗ cho $c$ và $d$, và $ad-bc$ thành $-2{,}83$.

![Hình 5. Hai sợi của ông thợ may ở miếng vá. Nếu khoảng cách đứng trước thì cây sào đứng ngoài lều. Nếu góc quay đứng trước thì sào đứng trong lều, và vẫn dài như thế. Số 1 và số 2 cho biết mũi tên nào thứ nhất, mũi tên nào thứ hai.](figs/05-vi.svg)

Với diện tích thì chẳng sao, vì diện tích chỉ hỏi độ dài. Với mưa thì có. Dùng đúng các cây sào của ông thợ may, mưa $(0;0;-1)$ cho $-s$ ở mỗi chỗ, và tổng trên hình chữ nhật của ông là $-9\pi\approx-28{,}27$ lít mỗi phút, như hôm thứ sáu. Dùng bản chép của Oliver thì được $+28{,}27$. Cả hai số đều nói về cùng một trận mưa. Dấu cộng nghĩa là nước đi về phía có nhãn, mà bây giờ nhãn lại nằm bên trong.

Vì sao tất cả các nhãn đều sai, mà không phải cái đúng cái sai? Vì định thức không thể đổi dấu giữa đường. Giá trị của định thức thay đổi không có bước nhảy, nên muốn đi từ dương sang âm thì phải bằng $0$ ở đâu đó. Ở đó cây sào không có độ dài, mà một cuốn sổ tốt thì không có chỗ nào như vậy, trừ ở mép tấm vải phẳng. Vậy với một chiếc lều liền một mảnh, cây sào trong hai cuốn sổ tốt hoặc chỉ cùng phía ở mọi chỗ, hoặc ngược phía nhau ở mọi chỗ.

## Những chỗ xấu

Ở mép thì ngay cả cuốn sổ tốt cũng có thể có chỗ xấu. Trên đỉnh lều $s=0$, và cây sào của ông thợ may dài $0$, dù vải ở đó vẫn trơn tru. Điều ấy không làm hỏng tổng, vì một điểm thì không có diện tích.

Rắc rối hơn là nửa quả bóng bán kính $2$, nếu ta tả nửa quả bóng bằng độ cao phía trên hình tròn. Gần mép, vải dựng gần như thẳng đứng, và các cây sào ở đó dài ra vô hạn. Vậy người ta lấy một hình tròn bán kính $b$ nhỏ hơn, rồi cho $b$ tiến dần tới $2$:

| Hình tròn bán kính $b$ | $1$ | $1{,}9$ | $1{,}99$ | $1{,}999$ |
|---|---:|---:|---:|---:|
| Độ dài sào ở mép hình tròn | $1{,}2$ | $3{,}2$ | $10{,}0$ | $31{,}6$ |
| Vải phía trên hình tròn, m² | $3{,}37$ | $17{,}29$ | $22{,}62$ | $24{,}34$ |

Dòng cuối có được nhờ hôm thứ tư: mỗi lát của quả bóng cần $2\pi\cdot2$ nhân với chiều cao của lát. Vải phía trên hình tròn đi từ độ cao $\sqrt{4-b^2}$ lên tới độ cao $2$, nên số vải là $4\pi(2-\sqrt{4-b^2})$. Số ấy tiến tới $8\pi\approx25{,}13$, đúng nửa quả bóng ta đã biết. Cuốn sổ này cho đáp số đúng, nhưng chỉ dưới dạng giới hạn.

![Hình 6. Nửa quả bóng cắt qua giữa, bên dưới là những dải đất rộng bằng nhau. Mỗi cây sào vẽ bằng một phần ba độ dài. Cây cuối cùng ứng với bán kính 1,9, còn ở bán kính 2 thì không có cây nào.](figs/06-vi.svg)

Người bán vải nghe hết mọi chuyện, rồi đưa ra một cuốn sổ thứ ba. Đó là sổ của ông thợ may, chỉ khác là góc quay chạy từ $0$ tới $4\pi$. Cây sào nào cũng đúng, chỗ nào cũng nằm trên lều, và số vải tính ra là khoảng $128{,}3$ mét vuông. Bà Nell mời ông ra khỏi lều, mời đủ hai lần. Một cuốn sổ chỉ được ghi hai địa chỉ cho cùng một chỗ khi những chỗ ấy gộp lại không có diện tích, như đường chỉ nơi một vòng quay khép lại.

## Con đường đã đi

![Hình 7. Từ hai cuốn sổ tới cuốn thứ ba, cuốn đếm chiếc lều hai lần.](figs/07-vi.svg)

Đúng trưa, trong lều chật kín người, và chẳng ai ở bàn tiệc hỏi địa chỉ cái ghế của mình. Hai người thợ ngồi cạnh nhau. Họ đã thống nhất rằng khoảng cách đứng trước, và NGOÀI là ở bên ngoài.

Tối hôm ấy Oliver rửa ba trăm cái đĩa. Cậu đã thử đánh số đĩa theo cách khác, và vẫn cứ là ba trăm. Chủ nhật, đồng cỏ vắng tanh. Trong cỏ còn lại ít vỏ cam, một dải giấy, và một khung cửa sổ rỗng cho gió thổi qua. Với những thứ ấy, ta tìm lại được bao nhiêu chuyện của tuần này?

## Bí mật toán học

> **Đổi tham số.** Cho mặt chính quy $\mathbf r$ trên $D$, và cho $u=u(s;t)$, $v=v(s;t)$ đưa miền $\tilde D$ lên $D$, một đổi một, các đạo hàm không có bước nhảy và $u_sv_t-v_su_t\ne0$. Khi ấy $\tilde{\mathbf r}(s;t)=\mathbf r(u(s;t);v(s;t))$ là cùng mặt ấy với tham số khác, và
>
> $$\tilde{\mathbf r}_s\times\tilde{\mathbf r}_t=(u_sv_t-v_su_t)\,(\mathbf r_u\times\mathbf r_v).$$
>
> **Diện tích và tích phân mặt** như nhau trong cả hai cuốn sổ: $\ \iint_{\tilde D}f\,\lVert\tilde{\mathbf r}_s\times\tilde{\mathbf r}_t\rVert\,ds\,dt=\iint_Df\,\lVert\mathbf r_u\times\mathbf r_v\rVert\,du\,dv$.
>
> **Thông lượng.** Nếu $\tilde D$ liền một mảnh thì định thức chỉ có một dấu. Dấu cộng thì thông lượng giữ nguyên, dấu trừ thì thông lượng đổi dấu.
>
> **Mặt phẳng tiếp xúc.** Ở mỗi chỗ, hai cuốn sổ cho cùng một mặt phẳng tiếp xúc và cùng một cặp vector pháp tuyến đơn vị $\pm\mathbf n$.

$u_s$, $v_s$, $u_t$, $v_t$ chính là các số $a$, $b$, $c$, $d$ trong truyện. Trên một tập không có diện tích, như mép của $\tilde D$, phép đổi có thể không một đổi một, hoặc định thức có thể bằng $0$. Định lý đổi biến lấy từ Chương 11. Có một điều ta tạm tin. Lấy hai cuốn sổ chính quy, cuốn nào cũng cho mỗi chỗ đúng một địa chỉ. Khi ấy, gần một chỗ tốt, luôn có một phép đổi số như vậy nối hai cuốn với nhau. Lý do nằm ở định lý hàm ngược của Chương 8.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cuốn sổ khác | Ô vuông, hoặc vòng tròn và tia | Chọn loại sợi hợp với hình |
| $ad-bc$ | Phần đất dưới tấm ván của ông | So hai cây sào ở cùng một chỗ |
| Cùng diện tích | Hai hình chữ nhật cho một vòng | Tin được tờ hóa đơn |
| Dấu | Nhãn nằm bên trong | Biết hai cuốn sổ có cùng phía ngoài không |
| Chỗ xấu | Đỉnh lều, mép, vòng thứ hai | Biết lúc nào phải nhìn kỹ |

## Thử nghĩ xem

1. Một bức tường tròn có bán kính $2$ và cao $2$. Bà Nell đo góc quay sao cho cả vòng là $2\pi$, và các cây sào của bà đều dài $2$. Một người thợ khác đo góc quay bằng độ, từ $0$ tới $360$. Sào của người ấy dài bao nhiêu, và người ấy tính ra diện tích nào?
2. Có người dùng sổ của ông thợ may nhưng đo góc quay theo chiều kim đồng hồ. Sào của người ấy đứng ở phía nào? Nếu lại viết góc quay trước khoảng cách thì sao?
3. Một tấm vải phẳng một mét vuông nằm trên cỏ. Có người cho địa chỉ $(s;t)$ ứng với chỗ $(s^2;t;0)$, với $s$ từ $-1$ tới $1$ và $t$ từ $0$ tới $1$. Người ấy tính ra diện tích nào, và thông lượng nào của mưa $(0;0;-1)$? Những điều kiện nào bị thiếu?

::: {.answers}
**Lời giải.** 1. Một độ bằng $\frac{2\pi}{360}$ đơn vị của bà, nên mũi tên dọc theo vòng và cả cây sào của người ấy ngắn đi theo đúng thừa số này: $2\cdot\frac{2\pi}{360}\approx0{,}035$. Tấm vải phẳng có diện tích $360\cdot2=720$, và $720\cdot2\cdot\frac{2\pi}{360}=8\pi$, như của bà Nell. 2. Đi theo chiều kim đồng hồ thì dấu đổi một lần, nên sào đứng bên trong. Đổi thứ tự thì dấu đổi thêm lần nữa, và sào lại đứng bên ngoài. 3. Hai mũi tên là $(2s;0;0)$ và $(0;1;0)$, nên cây sào là $(0;0;2s)$. Độ dài là $2|s|$, và tổng theo $s$ từ $-1$ tới $1$ bằng $2$, gấp đôi tấm vải. Mưa thì cho $-2s$, và hai nửa triệt tiêu nhau thành $0$. Có hai điều kiện bị thiếu. Tấm vải bị gấp lại ở $s=0$, nên hầu như chỗ nào cũng có hai địa chỉ, và cuốn sổ không phải là một đổi một. Còn định thức của phép đổi $u=s^2$, $v=t$ là $2s$. Định thức này bằng $0$ ở $s=0$, ngay giữa miền, và đổi dấu ở đó. Vì thế mà hai nửa của mưa triệt tiêu nhau.
:::

## Ghi chú lịch sử

**Không ai nhắc tên.** Nhà sử học Victor Katz viết rằng Mikhail Ostrogradski là người đầu tiên chứng minh công thức đổi biến trong tích phân kép bằng những mảnh nhỏ vô cùng, và cũng là người đầu tiên mở rộng định lý ấy cho số biến tùy ý. Ostrogradski sinh năm 1801, ở vùng đất nay là Ukraina. Hồi nhỏ, lúc nào trong túi ông cũng có một hòn đá buộc sợi dây dài, để đo xem giếng sâu bao nhiêu. Năm 1822 ông tới Paris học, và dọc đường bị cướp. Theo Katz, về sau các nhà toán học khác tìm lại được những kết quả ấy mà không nhắc gì tới ông.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Mikhail Vasilevich Ostrogradski", MacTutor History of Mathematics, có trích lời Victor Katz.*

---
title: Tấm gương của ông Householder
form: 2
quote: "Lối ra vườn. Tạm thời xin mời đi qua gác mái."
by: "Tấm biển lệch ngoài hành lang"
---

Oliver đã đứng cãi nhau với tấm gương lớn ngoài hành lang được mười phút, và cậu đang thua.

Cậu quả quyết rằng gương đổi trái thành phải. Cậu giơ tay phải thì cậu bé trong gương giơ tay trái, còn phải chứng minh gì nữa. Cậu bé trong gương không cãi.

"Nó cố tình làm thế đấy," Oliver nói.

Nhưng cô bé Alice hỏi: vậy sao cậu ta không đứng lộn đầu xuống đất? Gương đâu biết phía nào là trên. Đã đổi trái với phải thì cũng phải đổi trên với dưới chứ.

Hai bạn bèn thử từng hướng một. Cửa sổ ở bên cạnh Oliver, trần nhà ở trên đầu.

| Oliver chỉ | Cậu bé trong gương chỉ |
|---|---|
| lên trần nhà | lên trần nhà |
| sang cửa sổ bên cạnh | sang cửa sổ bên cạnh |
| thẳng vào gương | thẳng vào Oliver |

Trên vẫn là trên, cửa sổ vẫn là cửa sổ. Chỉ có đúng một hướng bị quay ngược, là hướng đâm thẳng vào mặt gương. Chẳng ai đổi tay của ai cả. Oliver nhìn vào gương, còn cậu bé kia nhìn ra. Muốn so hai người, ta thầm xoay cậu bé trong gương cho quay mặt cùng phía với Oliver, và chính vì ta xoay như thế mà bàn tay ấy thành tay trái.

![Hình 1. Mũi tên chỉ lên trên thì vẫn chỉ lên trên. Mũi tên đâm thẳng vào gương thì quay ngược lại, cánh tay Oliver cũng vậy.](figs/01-vi.svg)

Sau lưng hai bạn là tấm biển "Lối ra vườn", vẫn đang chỉ xiên lên trên, như thể vườn ở trên gác mái. Hai bạn ra đây cũng vì tấm biển ấy. Cả hành lang chỉ có mỗi tấm gương là dùng được, và giờ ít ra đã biết gương làm gì. Gương dựng đứng thì trên vẫn là trên, chẳng giúp gì cho một tấm biển lệch. Nhưng tấm gương này treo trên hai cái chốt giữa hai cột, muốn ngả bao nhiêu cũng được. Liệu gương ngả đi có đưa được một tấm biển về nằm ngang?

## Một lần tới mặt gương, một lần nữa ra sau gương

Hướng đi thẳng ra khỏi mặt gương gọi là **pháp tuyến** của gương, ta viết thành một mũi tên $\mathbf v$. Với mũi tên $\mathbf x$ bất kỳ, ta làm như đã làm với ngọn tháp: tách thành phần dọc theo $\mathbf v$, tức là hình chiếu lên $\mathbf v$, và phần còn lại vuông góc với $\mathbf v$. Phần còn lại nằm trong mặt gương nên ở yên. Còn hình chiếu thì quay ngược.

Muốn cho hình chiếu quay ngược, ta bớt hình chiếu đi hai lần. Bớt lần thứ nhất, đầu mũi tên chạm mặt gương. Bớt lần thứ hai, đầu mũi tên ra sau gương một quãng đúng bằng quãng trước:

$$H\mathbf x=\mathbf x-2\,\frac{\langle\mathbf v,\mathbf x\rangle}{\langle\mathbf v,\mathbf v\rangle}\,\mathbf v$$

Hãy dựng một tấm gương dọc theo con đường cũ dẫn tới tháp. Đường có hướng $(2;1)$, nên $\mathbf v=(-1;2)$ là một pháp tuyến. Ngọn tháp ở $\mathbf x=(4;3)$. Hai tích là $\langle\mathbf v,\mathbf x\rangle=2$ và $\langle\mathbf v,\mathbf v\rangle=5$. Bớt $\tfrac25\mathbf v$ một lần thì tới $(4{,}4;\ 2{,}2)$, nơi có viên sỏi trắng. Bớt lần nữa thì tới $(4{,}8;\ 1{,}4)$, nơi ngọn tháp trong gương đứng.

![Hình 2. Đường đi của ngọn tháp qua gương. Viên sỏi nằm đúng giữa đường.](figs/02-vi.svg)

Pháp tuyến dài ngắn thế nào không quan trọng, vì $\mathbf v$ dài gấp đôi thì phân số nhỏ đi một nửa. Chỉ cần pháp tuyến khác mũi tên $\mathbf 0$, vì mũi tên $\mathbf 0$ không có hướng.

Gương giữ nguyên mọi độ dài. Hai phần vuông góc với nhau, nên bình phương độ dài bằng tổng bình phương của hai phần, mà bình phương thì không phân biệt mũi tên chỉ tới hay chỉ lui. Vậy cỗ máy $H$ là một ma trận trực giao, và trong mặt phẳng, đó chính là phép lật trong bếp hôm nọ. Phép lật, phép đối xứng trục, **phép phản xạ**: ba tên gọi, một việc. Gương còn một điều hay nữa. Ảnh của ảnh lại là chính vật ấy, nên $HH=I$. Muốn quay về, cứ dùng lại chính cỗ máy này.

## Gương nào đưa biển về nằm ngang?

Tính từ cái đinh, tấm biển là mũi tên $(3;4)$, dài $5$. Nếu nằm ngang và chỉ ra vườn thì phải là $(5;0)$. Gương không đời nào cho ra $(6;0)$ được, vì gương giữ nguyên độ dài. Nhưng $(5;0)$ thì có được không?

Tấm gương có bánh xe. Hai bạn đẩy một bên gương áp vào tường, cho cái chốt nằm ngay chỗ cái đinh, rồi Oliver ngả mặt gương khi nhiều khi ít. Mỗi lần tấm biển trong gương chỉ một hướng khác, nhưng lần nào đầu biển cũng ở trên cùng một đường tròn. Có lần biển chỉ vào hũ mứt mận trên kệ.

![Hình 3. Ba độ ngả của gương và ba ảnh của tấm biển. Ảnh nào cũng nằm trên đường tròn bán kính 5.](figs/03-vi.svg)

Alice không đụng vào gương mà nhìn lên tường. Gương chỉ đẩy mũi tên đi dọc theo pháp tuyến. Vậy quãng đường từ chỗ cũ tới chỗ mới phải chính là hướng của pháp tuyến, và cô chỉ việc viết ra:

$$\mathbf v=\mathbf x-\mathbf y=(3;4)-(5;0)=(-2;4)$$

Cô thử lại. Hai tích là $\langle\mathbf v,\mathbf x\rangle=-6+16=10$ và $\langle\mathbf v,\mathbf v\rangle=4+16=20$. Hai lần $\tfrac{10}{20}$ là $1$, nên bớt đi vừa đúng một $\mathbf v$, và $(3;4)-(-2;4)=(5;0)$. Còn tấm gương thì vuông góc với $\mathbf v$. Gương nằm theo hướng $(2;1)$, tức là phải ngả xuống nhiều, gần như một mặt bàn.

![Hình 4. Hiệu của hai mũi tên là pháp tuyến. Gương đi qua điểm chính giữa.](figs/04-vi.svg)

Bớt đi vừa đúng một $\mathbf v$ không phải do may. Hai mũi tên dài bằng nhau, nên đường nối cái đinh với điểm giữa hai đầu mũi tên thì vuông góc với hiệu của chúng. Mũi tên từ đinh tới điểm giữa là một nửa của $\mathbf x+\mathbf y$, và tích cho biết:

$$\langle\mathbf x+\mathbf y,\ \mathbf x-\mathbf y\rangle=\|\mathbf x\|^2-\|\mathbf y\|^2=0$$

Tích này gồm bốn phần, trong đó hai phần $-\langle\mathbf x,\mathbf y\rangle$ và $\langle\mathbf y,\mathbf x\rangle$ đã triệt tiêu nhau. Vậy cứ đặt gương đi từ cái đinh qua điểm giữa ấy. Hai mũi tên dài khác nhau thì không ra số $0$, và không tấm gương nào giúp được. Còn nếu $\mathbf x$ và $\mathbf y$ dài bằng nhau mà không trùng nhau, có đúng một tấm gương đi qua cái đinh đổi chỗ chúng. Không cần biết góc nào cả, chỉ cần một phép trừ.

Hai bạn ngả gương cho đúng hướng ấy. Trong gương, tấm biển giờ nằm ngang, chỉ ra cửa vườn, dù chữ trên đó viết ngược, đã là phép lật thì phải thế. Alice lấy phấn vạch hướng của ảnh lên tường. Phải vạch trước như thế, vì xoay biển thì ảnh cũng xoay theo. Rồi hai bạn đẩy gương sang bên, và Oliver xoay tấm biển thật quanh cái đinh cho nằm đúng vạch phấn. Giáo sư đi ngang qua, hỏi ai đã đo góc. Chẳng ai đo cả.

## Tấm gương kia

Còn một mũi tên nằm ngang nữa cũng dài $5$, nhưng chỉ về phía ngược lại, vào tủ để chổi: $(-5;0)$. Tấm gương dẫn tới đó có pháp tuyến $(3;4)-(-5;0)=(8;4)$. Tích của hai pháp tuyến là $-16+16=0$, nên hai tấm gương vuông góc với nhau.

![Hình 5. Hai tấm gương cho một tấm biển. Một tấm đưa biển chỉ ra vườn, một tấm đưa biển chỉ vào tủ để chổi.](figs/05-vi.svg)

Nếu tính chính xác thì hai tấm tốt như nhau. Nhưng máy tính chỉ giữ được một số chữ số nhất định, và khi ấy hai tấm khác nhau xa. Giả sử tấm biển đã gần nằm ngang, $\mathbf x=(5;\ 0{,}2)$, và ta chỉ tính với hai chữ số thập phân. Độ dài đúng là $5{,}004$, ta ghi $5{,}00$.

| | gương gần | gương xa |
|---|---|---|
| Muốn có | (5,00; 0) | (−5,00; 0) |
| Số đầu tiên của pháp tuyến | 5 − 5,00 = 0,00 | 5 + 5,00 = 10,00 |
| Đáng lẽ phải là | −0,004 | 10,004 |
| Pháp tuyến | (0; 0,2) | (10; 0,2) |
| Kết quả | (5; −0,20) | (−5,00; 0,00) |

Gương gần phải dựa vào một hiệu rất nhỏ của hai số gần bằng nhau, mà làm tròn đã nuốt mất cả cái hiệu ấy. Ảnh qua gương gần vẫn lệch y như trước, chỉ khác là lệch xuống dưới. Ở gương xa, hai số được cộng lại, và sai $0{,}004$ thì chẳng hại gì tới số $10$. Từ đó có quy tắc: mũi tên đang ngả về phía nào thì đưa sang phía ngược lại. Dấu trừ sinh ra lúc ấy không phải là sai số. Ta biết trước là có dấu ấy, và cuối cùng đổi lại dấu là được.

![Hình 6. Mũi tên gần nằm ngang, chiều cao vẽ lớn gấp mười lần. Gương gần nằm ngang và đưa mũi tên xuống dưới. Gương xa đứng thẳng, và mũi tên tới đúng đích.](figs/06-vi.svg)

::: {.verse}
**Lời dặn người ngả gương**

| Biển treo chỉ ngược chỉ xiên,
| Muốn nằm ngang lại, chẳng phiền thước đo.
| Lấy nơi đang chỉ, trừ cho
| Nơi cần chỉ tới, khỏi lo tìm gương.
| Nếu hai nơi sát một phương,
| Đưa sang phía ngược là đường chắc hơn.
:::

## Các số 0 đi xuống từng bậc

Chỉ vì một tấm biển mà làm từng ấy việc thì hơi phí công. Nhưng các cột của ma trận cũng là những tấm biển, và "nằm ngang" lúc này nghĩa là mọi số dưới số đầu tiên đều bằng $0$. Lấy

$$A=\begin{pmatrix}1&-4&-3\\2&2&-1\\2&3&1\end{pmatrix}$$

Cột thứ nhất $(1;2;2)$ dài $3$. Gương xa đưa cột này tới $(-3;0;0)$, pháp tuyến là $(1;2;2)-(-3;0;0)=(4;2;2)$. Cả ba cột cùng đi qua tấm gương này. Chẳng hạn cột thứ hai $(-4;2;3)$ có tích với pháp tuyến là $-16+4+6=-6$, còn bình phương độ dài của pháp tuyến là $24$. Hai lần $\tfrac{-6}{24}$ là $-\tfrac12$, nên ta cộng thêm nửa pháp tuyến và được $(-2;3;4)$. Bây giờ phần dưới của cột thứ hai là $(3;4)$, đúng tấm biển hồi nãy. Gương xa của tấm biển có pháp tuyến $(8;4)$. Hàng thứ nhất đã xong, không ai được đụng vào nữa. Vì thế ta thêm một số $0$ ở đầu: gương có pháp tuyến $(0;8;4)$ chỉ thay đổi vị trí thứ hai và thứ ba. Gương này đưa phần ấy tới $(-5;0)$.

$$A\ \xrightarrow{\ H_1\ }\ \begin{pmatrix}-3&-2&1\\0&3&1\\0&4&3\end{pmatrix}\ \xrightarrow{\ H_2\ }\ \begin{pmatrix}-3&-2&1\\0&-5&-3\\0&0&1\end{pmatrix}=R$$

Liệu gương thứ hai có làm hỏng việc của gương thứ nhất? Không thể. Hàng thứ nhất ở yên nhờ số $0$ trong pháp tuyến. Còn cột thứ nhất $(-3;0;0)$ có tích với pháp tuyến ấy bằng $0$. Cột ấy nằm trong mặt gương, mà cái gì nằm trong mặt gương thì ở yên.

![Hình 7. Hai tấm gương, và các số 0 đi xuống từng bậc. Ô vàng còn đang làm, ô xanh đã xong.](figs/07-vi.svg)

Cuối cùng ta có một tam giác, như tam giác biên lai trong hộp của bác William, và đúng là cùng một thứ. Ta có $H_2H_1A=R$. Soi lại lần nữa vào chính tấm gương ấy thì gì cũng về chỗ cũ, nên $A=H_1H_2R$, và $Q=H_1H_2$ trực giao, vì hai cỗ máy đều giữ nguyên mọi độ dài thì chạy nối nhau cũng giữ nguyên. Lại là $A=QR$. Bác William bớt hình chiếu cho tới khi các thanh vuông góc, và xấp biên lai là thứ còn lại. Gương thì làm ra từng số $0$ cho tới khi còn lại xấp biên lai, và các thanh vuông góc cũng ra theo. Nếu các cột độc lập tuyến tính, hai kết quả chỉ có thể khác nhau ở dấu, vì gương xa hay để lại dấu trừ trên đường chéo chính.

## Thanh gỗ gần như nằm bẹp

Còn một lời hứa từ xưởng của bác William. Khi một thanh xiên gần như nằm trong mặt phẳng của các thanh kia, cách của bác để lại một mẩu rất nhỏ, mà mẩu ấy phần lớn là sai số làm tròn. Alice cho máy tính của giáo sư chỉnh các thanh $(1;\tfrac12;\tfrac13;\dots)$, $(\tfrac12;\tfrac13;\tfrac14;\dots)$, $(\tfrac13;\tfrac14;\tfrac15;\dots)$ và cứ thế tiếp tục, càng về sau càng ngả sát vào nhau. Có bốn thanh thì mỗi thanh gồm bốn số, có tám thanh thì mỗi thanh gồm tám số.

Máy làm theo ba cách. Lần đầu máy làm như bác William, đo mọi hình chiếu trên thanh gỗ lúc mới đưa tới. Lần sau, máy đo từng hình chiếu trên phần gỗ còn lại, tức là khi đã bớt các hình chiếu trước. Trên giấy, hai cách cho cùng một kết quả, như ta đã thấy ở xưởng. Lần thứ ba máy dùng gương. Sau mỗi lần, Alice tìm trong các thanh mới hai thanh có góc xa $90°$ nhất.

| Số thanh | Góc tệ nhất, đo trên thanh lúc mới đưa tới | Góc tệ nhất, đo trên phần còn lại | Góc tệ nhất, dùng gương |
|---:|---:|---:|---:|
| 4 | 90° | 90° | 90° |
| 6 | 90° | 90° | 90° |
| 8 | chưa tới 1° | 90° | 90° |
| 12 | chưa tới 1° | chưa tới 80° | 90° |

![Hình 8. Hai thanh lệch nhất trong tám thanh mới. Bên trái, mọi hình chiếu đều đo trên thanh lúc mới đưa tới. Bên phải làm bằng gương.](figs/08-vi.svg)

Với tám thanh, trong số các thanh "đã vuông góc" theo cách của bác William có hai thanh gần như chập vào nhau. Hình chiếu nào cũng kèm một sai số làm tròn nhỏ, và khi đã bớt đi gần hết thanh gỗ thì phần còn lại hầu như chỉ là những sai số ấy. Ai đo trên phần còn lại thì đo luôn cả các sai số đã mắc, và nhờ vậy lại bớt đi được một phần. Cách ấy đỡ được khá lâu, nhưng đến mười hai thanh thì không đỡ nổi nữa.

Còn gương thì không thấy khó khăn gì. Vì pháp tuyến lệch kiểu gì thì gương vẫn cứ là gương. Dù sai số làm tròn đẩy pháp tuyến lệch đi một chút, cỗ máy vẫn trực giao, mà máy trực giao không phóng to sai số cũ, như vụn bánh trong bếp đã cho thấy. Với vài thanh chỉ hơi ngả, cách của bác William vẫn tốt và dễ hiểu hơn. Nhưng các chương trình máy tính thông dụng để tìm $A=QR$ thì dùng gương.

Người ta thậm chí không viết ma trận $H$ ra. Với một cột có một nghìn số, $H$ sẽ có một triệu số. Công thức chỉ cần tích của các cột số và một phép trừ, cỡ vài nghìn bước nhỏ.

## Con đường đã đi

![Hình 9. Từ một cuộc cãi nhau với gương tới một xấp biên lai hình tam giác.](figs/09-vi.svg)

Tấm biển bây giờ chỉ ra vườn, và Oliver đã làm lành với cậu bé trong gương. Cậu vẫn khăng khăng rằng chuyện hai bàn tay là cậu đúng, chỉ có lý do là sai.

Từ nhà hát nhỏ tới hành lang này, cùng một điều đã giúp hết lần này đến lần khác. Hai hướng vuông góc không quấy rầy nhau, nên cứ hỏi hướng này mà để yên hướng kia. Cuối hành lang có một cánh cửa xưa nay vẫn khóa. Hôm nay cửa mở, trên cửa treo tấm thiếp có nét chữ của giáo sư: "Phòng thí nghiệm. Thứ gì cũng được sờ vào." Tự tay ngả tấm gương thì sẽ thấy những gì?

## Bí mật toán học

> Với $\mathbf v\ne\mathbf 0$, **phép phản xạ Householder** có pháp tuyến $\mathbf v$ là
>
> $$H=I-2\,\frac{\mathbf v\mathbf v^{\mathsf T}}{\mathbf v^{\mathsf T}\mathbf v},\qquad H\mathbf x=\mathbf x-2\,\frac{\langle\mathbf v,\mathbf x\rangle}{\langle\mathbf v,\mathbf v\rangle}\,\mathbf v$$
>
> Ta có $H^{\mathsf T}=H$ và $HH=I$, nên $H$ trực giao. Phép này đưa $\mathbf v$ tới $-\mathbf v$ và giữ yên mọi mũi tên vuông góc với $\mathbf v$.
>
> **Đưa tới đích:** nếu $\|\mathbf x\|=\|\mathbf y\|$ và $\mathbf x\ne\mathbf y$ thì với $\mathbf v=\mathbf x-\mathbf y$ ta có $H\mathbf x=\mathbf y$.
>
> **Phân tích QR bằng gương:** với ma trận vuông $A$ có $n$ cột, nhiều nhất $n-1$ phép phản xạ là được ma trận tam giác trên, $H_{n-1}\cdots H_1A=R$. Khi đó $A=QR$ với $Q=H_1\cdots H_{n-1}$.

Trong $\mathbf v\mathbf v^{\mathsf T}$, cột đứng trước hàng. Tích này là cả một ma trận, có số $v_iv_j$ ở hàng $i$, cột $j$. Trong $\mathbf v^{\mathsf T}\mathbf v$ thì hàng đứng trước, và đó là con số $\langle\mathbf v,\mathbf v\rangle$. Vậy công thức đầu tiên nói: để nguyên mọi thứ, rồi bớt hình chiếu lên $\mathbf v$ đi hai lần.

## Sổ tay của Alice

| Ý chính | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Pháp tuyến | Cánh tay chỉ thẳng vào gương | Tả một tấm gương bằng một mũi tên |
| Bớt đi hai lần | Ngọn tháp, viên sỏi, ngọn tháp trong gương | Tính ảnh |
| $HH=I$ | Ảnh của ảnh | Quay về bằng chính tấm gương ấy |
| $\mathbf v=\mathbf x-\mathbf y$ | Tấm gương qua điểm chính giữa | Đưa mũi tên tới chỗ mình muốn |
| Gương xa | Tấm biển chỉ vào tủ để chổi | Không mất gì khi làm tròn |
| Dùng gương để có $A=QR$ | Các số 0 đi xuống từng bậc | Có các cột luôn vuông góc |

## Thử nghĩ xem

1. Gương nào đổi chỗ $(0;1)$ và $(1;0)$? Tìm một pháp tuyến và hướng của gương.
2. Một tấm biển chỉ tới $(-3;4)$. Trong hai đích nằm ngang, đích nào an toàn cho máy tính, và pháp tuyến là gì?
3. Trong không gian có tấm gương với pháp tuyến $(1;1;1)$. Gương ấy đưa $(1;2;3)$ tới đâu?

::: {.answers}
**Lời giải.** 1. Hiệu là $(0;1)-(1;0)=(-1;1)$, và gương dựng theo hướng $(1;1)$. 2. Mũi tên chỉ sang trái, nên đích xa là $(5;0)$. Pháp tuyến là $(-3;4)-(5;0)=(-8;4)$. 3. Hai tích là $6$ và $3$, hai lần $\tfrac63$ là $4$. Vậy $(1;2;3)-4\,(1;1;1)=(-3;-2;-1)$. Cả hai mũi tên đều có bình phương độ dài bằng $14$.
:::

## Ghi chú lịch sử

**Nhà triết học giữa các ma trận.** Alston Householder ban đầu học triết. Năm 1937 ông nhận bằng tiến sĩ toán ở Chicago, rồi tám năm liền nghiên cứu toán học của sự sống. Năm 1946 ông về phòng thí nghiệm Oak Ridge ở Tennessee và chuyển sang việc tính toán trên những máy tính mới. Bài báo về những tấm gương ra đời năm 1958. Bài chỉ có bốn trang, từ trang 339 đến trang 342, và dùng đúng cách của Alice: chỉ cần một phép trừ hai mũi tên là mọi số trong cột thành $0$, trừ số đầu tiên.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Alston Scott Householder", MacTutor, Đại học St Andrews; A. S. Householder, "Unitary Triangularization of a Nonsymmetric Matrix", Journal of the ACM 5 (1958), 339 đến 342.*

**Trật tự giữa đám lộn xộn.** Những năm 1950 có rất nhiều cách giải các hệ phương trình lớn, mà chưa ai so sánh chúng với nhau cho có hệ thống. James Wilkinson, một bậc thầy trong ngành, viết rằng có được trật tự giữa đám lộn xộn ấy trước hết là nhờ Householder. Ông đã chỉ ra nhiều cách trông khác hẳn nhau nhưng thật ra chỉ là một. Tháng 4 năm 1961 ông mời đồng nghiệp khắp thế giới tới Tennessee để bàn những chuyện như vậy. Các cuộc gặp ấy vẫn tiếp tục, và ngày nay mang tên ông. Hai con đường tới $A=QR$, một dùng hình chiếu và một dùng gương, là một ví dụ rất hợp để bàn ở đó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Alston Scott Householder", MacTutor, Đại học St Andrews.*

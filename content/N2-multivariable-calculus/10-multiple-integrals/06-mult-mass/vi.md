---
title: Tuyết nặng và tuyết nhẹ
form: 2
quote: "Tôi đâu có nặng, tôi chỉ già và ngồi yên lâu quá thôi."
by: "Một đống tuyết tháng Giêng, khi bị mời đi chỗ khác"
---

Cái cân ở lối đi trong kho tuyết thật thà chẳng kém gì ông chủ, và sáng hôm ấy, vì nó mà ông ăn sáng mất cả ngon. Hai cái bình đứng đó, bình nào cũng chứa hai mươi lít, bình nào cũng đầy đến miệng. Trừ vỏ ra, bình thứ nhất nặng tám kilôgam. Bình thứ hai nặng có hai.

"Bao nhiêu năm nay tôi trả tiền theo lít," ông bán sữa nói. "Vậy tôi đã mua cái gì thế này?"

Phần lớn là không khí. Tuyết mới nằm xốp như một đống lông vũ. Sang tháng Giêng, tuyết lún xuống vì chính sức nặng của mình, và đến tháng Ba thì cũng cái bình ấy chứa được số kilôgam gấp bốn. Bình thứ nhất được xúc đầy ở cuối kho, nơi có tuyết cũ, còn bình thứ hai thì xúc ngay cạnh cửa. Vậy gặp thứ tuyết nào cũng phải hỏi: một lít nặng bao nhiêu? Ở bình này là $8:20=0{,}4$ kilôgam, ở bình kia là $2:20=0{,}1$. Khối lượng chia cho thể tích gọi là **khối lượng riêng**, hay **mật độ**. Người ta ghi bằng chữ Hy Lạp $\rho$, đọc là "rô".

Trong một cái bình, mật độ chỉ là một con số. Nhưng ở lối đi còn có một cái rương dài, và ở đó thì không phải thế. Rương dài $2$ mét về đông, rộng $1$ mét về bắc, tuyết bên trong dày nửa mét. Người ta đã đổ tuyết cũ vào từ đầu tây, kết thúc bằng tuyết mới ở đầu đông, và ở quãng giữa thì hai thứ trộn vào nhau. Cô bé Alice ấn một cái vòng xuống tuyết ở nhiều chỗ rồi cân phần tuyết nằm trong vòng. Vì chỗ nào tuyết cũng dày như nhau, cô ghi xem trên một mét vuông đáy rương có bao nhiêu kilôgam:

$$\rho(x,y)=200-75x$$

Tức là $200$ ở đầu tây và $50$ ở đầu đông. Đây cũng là mật độ, nhưng tính trên mét vuông chứ không tính theo lít, nên có tên riêng là **mật độ mặt**. Từ đây ta nói gọn là mật độ.

![Hình 1. Cái rương và đáy rương trên bản đồ. Chỗ nào màu càng đậm thì trên một mét vuông càng có nhiều kilôgam.](figs/01-vi.svg)

## Cái rương nặng bao nhiêu

Một chỗ thì không có kích cỡ, cũng không có cân nặng, vậy mà Alice lại ghi một số kilôgam bên cạnh. Số ấy là mật độ. Ta lấy một ô nhỏ quanh chỗ ấy, chia số kilôgam trong ô cho diện tích ô, rồi cho ô nhỏ dần. (Tuyết gồm những hạt, và ô phải luôn lớn hơn một hạt rất nhiều. Ta tính như thể tuyết chia nhỏ được mãi.)

Từ mật độ tính ngược lại khối lượng thì ta đã quen. Trên một ô nhỏ, mật độ gần như không đổi, nên khối lượng của ô gần bằng mật độ nhân diện tích. Cộng mọi ô lại, rồi lấy lưới mịn dần. Đó là một tổng Riemann, và giới hạn của tổng là một tích phân:

$$m=\iint_D\rho\,dA$$

Ở đây chỉ cần bốn dải, mỗi dải rộng nửa mét. Trong mỗi dải, mật độ giảm đều, nên giá trị ở giữa dải chính là giá trị trung bình.

| Dải, $x$ | từ 0 đến 0,5 | từ 0,5 đến 1 | từ 1 đến 1,5 | từ 1,5 đến 2 |
|---|---:|---:|---:|---:|
| Mật độ ở giữa dải | 181,25 | 143,75 | 106,25 | 68,75 |
| Khối lượng, kilôgam | 90,625 | 71,875 | 53,125 | 34,375 |

Bốn khối lượng cộng lại được $250$ kilôgam. Tích phân cũng nói như vậy: $\int_0^2(200-75x)\,dx=400-150=250$.

![Hình 2. Mật độ ở phía trên mỗi chỗ x, và khối lượng của bốn dải. Diện tích dưới đường thẳng là khối lượng của cả rương.](figs/02-vi.svg)

## Khúc gỗ phải nằm ở đâu

Cái rương phải ra sân, và Oliver biết cách. Chỉ cần kê một khúc gỗ tròn bên dưới, thế là một đứa trẻ dùng một ngón tay cũng giữ được rương thăng bằng. Cậu kê khúc gỗ đúng chính giữa, tại $x=1$, rồi chìa ngón tay ra. Bạn thử đoán xem cái rương làm gì.

Rương chúi về phía tây. Từ khúc gỗ đến đầu tây có $162{,}5$ kilôgam, còn phía bên kia chỉ có $87{,}5$.

::: {.verse}
**Khúc gỗ kê giữa rương**

| Giữa rương kê một khúc cây,
| Rương bèn chúi xuống, đè giày lẫn chân.
| Tuyết già, tuyết trẻ phải cân,
| Rồi đo mỗi đống nằm gần hay xa.
:::

Vậy có phải dời khúc gỗ đến chỗ mà hai bên nặng bằng nhau không? Cũng không đúng. Ai từng chơi bập bênh đều biết: một đứa bé nhẹ ngồi tít ngoài đầu vẫn giữ được một đứa bé nặng ngồi gần giữa. Điều quyết định là khối lượng nhân với khoảng cách đến khúc gỗ. Rương nằm yên khi tổng các tích ấy ở phía tây bằng tổng ở phía đông. Đặt khúc gỗ tại $\bar x$. Chỗ $x$ cách khúc gỗ $x-\bar x$, ở phía tây thì số này âm, nên điều kiện là

$$\iint_D(x-\bar x)\,\rho\,dA=0,\qquad\text{tức là}\qquad\bar x=\frac1m\iint_Dx\,\rho\,dA$$

Với cái rương, tích phân là $\int_0^2x(200-75x)\,dx=400-200=200$, và $\bar x=\frac{200}{250}=0{,}8$. Hai bạn lăn khúc gỗ hai mươi xentimét về phía tây, và một ngón tay của Oliver là đủ.

![Hình 3. Ở trên: khúc gỗ nằm chính giữa, rương chúi về phía tây. Ở dưới: khúc gỗ ở 0,8 mét, rương nằm yên. Các mũi tên cho thấy khối lượng của từng dải.](figs/03-vi.svg)

Đi về phía bắc thì mật độ trong rương không thay đổi, nên theo hướng nam bắc, chỗ thăng bằng ở chính giữa, tại $\bar y=\frac12$. Điểm $(\bar x;\ \bar y)=(0{,}8;\ 0{,}5)$ gọi là **khối tâm**. Đó là trung bình của mọi chỗ, trong đó chỗ nào nặng bao nhiêu thì được tính bấy nhiêu. Chỉ một điểm mà đủ cho mọi khúc gỗ: khúc gỗ nằm chéo dưới điểm này cũng được. Với một đường chéo đi qua khối tâm, khoảng cách từ chỗ $(x;\ y)$ đến đường ấy là

$$\alpha\,(x-\bar x)+\beta\,(y-\bar y),$$

trong đó $\alpha$ và $\beta$ là hai số cố định, và ở một bên đường thì khoảng cách này mang dấu âm. (Chẳng hạn, với đường chạy đúng về đông bắc, hai số ấy là $0{,}71$ và $-0{,}71$.) Nhân với khối lượng rồi cộng trên cả rương. Phần thứ nhất cho $\alpha\cdot0$, phần thứ hai cho $\beta\cdot0$, nên trên khúc gỗ này rương cũng nằm yên.

## Cái nắp trên đầu cán chổi

Căn phòng tròn có một cái nắp gỗ đậy ô cửa trời, mở ra làm hai nửa. Mỗi nửa là một nửa hình tròn bán kính $1$ mét, gỗ chỗ nào cũng dày như nhau. Ông bán sữa muốn đỡ một nửa nắp trên đầu cán chổi mà đi, như người hầu bàn nâng cái khay. Cán chổi phải chống vào đâu?

Ta đặt cạnh thẳng dọc theo trục x, trung điểm của cạnh ở $(0;\ 0)$. Phần bên trái của nửa nắp đối xứng với phần bên phải. Với mỗi chỗ ở $x$ có một chỗ ở $-x$ nặng đúng bằng thế, và hai tích triệt tiêu nhau. Vậy $\bar x=0$ mà chẳng phải tính gì, và khối tâm nằm trên trục đối xứng, tức đường đi từ trung điểm cạnh thẳng lên đỉnh vòng cung. Hễ cả hình dạng lẫn mật độ của một vật đều đối xứng qua một đường như thế, **tính đối xứng** giúp ta bớt hẳn một tích phân.

Giờ đến chiều cao. Cái nắp cao từ $0$ đến $1$. Bạn có định thử $\frac12$ không? Gỗ đều nhau nên mật độ giản ước mất trong phân số, và ta có thể lấy $\rho=1$. Diện tích là một nửa của $\pi$. Cắt về bắc, nhát cắt tại $x$ chạy từ $0$ đến $\sqrt{1-x^2}$:

$$\iint_Dy\,dA=\int_{-1}^1\int_0^{\sqrt{1-x^2}}y\,dy\,dx=\int_{-1}^1\frac{1-x^2}2\,dx=\frac23$$

Do đó $\bar y=\frac23:\frac\pi2=\frac4{3\pi}\approx0{,}424$. Cán chổi phải chống thấp hơn điểm giữa, vì cái nắp rộng ở dưới, hẹp ở trên, nên phần gỗ nằm thấp nhiều hơn.

![Hình 4. Nửa cái nắp. Bên trái: hai chỗ nặng bằng nhau ở hai bên trục đối xứng. Bên phải: khối tâm ở độ cao 0,424, thấp hơn điểm giữa.](figs/04-vi.svg)

Khối tâm thậm chí không nhất thiết phải nằm trong gỗ. Một cái vòng sắt có khối tâm ở chính giữa lỗ, nơi chẳng cán chổi nào tìm được chỗ mà chống.

## Cái bàn không muốn quay

Người ta rót đầy các bình trên một tấm ván vuông $1$ nhân $1$ mét. Ván nặng $6$ kilôgam và quay quanh một cái chốt sắt ở giữa. Trên ván có hai bình, mỗi bình $5$ kilôgam. Khi hai bình đứng sát chốt, chỉ cần đẩy bằng ngón cái là ván quay. Rồi Alice dời hai bình ra phía hai góc ván, và ngón cái bắt đầu đau. Cái cân thì chẳng nhận ra khác biệt nào.

Lý do nằm ở tốc độ. Khi ván quay, một chỗ cách chốt $r$ chạy nhanh gấp $r$ lần một chỗ cách chốt $1$. **Động năng** của chỗ ấy, tức năng lượng do chuyển động mà có, bằng $\frac12$ khối lượng nhân bình phương tốc độ, nên khoảng cách cũng được bình phương. Xa gấp đôi thì tốn gấp bốn. Cộng khối lượng nhân bình phương khoảng cách trên cả vật, ta được **mômen quán tính** của vật:

$$I=\iint_Dr^2\rho\,dA,\qquad r^2=x^2+y^2$$

Ván của ta trải từ $-\frac12$ đến $\frac12$ theo cả hai hướng, và $6$ kilôgam nằm trên đúng một mét vuông, nên $\rho=6$. Ta cắt về bắc trước:

$$I=\int_{-1/2}^{1/2}\int_{-1/2}^{1/2}6\,(x^2+y^2)\,dy\,dx=\int_{-1/2}^{1/2}6\Big(x^2+\frac1{12}\Big)dx=6\Big(\frac1{12}+\frac1{12}\Big)=1$$

Ở đây $\frac1{12}$ là tích phân của $y^2$ từ $-\frac12$ đến $\frac12$, rồi sau đó là của $x^2$. (Tính tương tự, tấm ván từ $-a$ đến $a$ và từ $-b$ đến $b$, khối lượng $m$, có $I=\frac m3(a^2+b^2)$.)

Mỗi cái bình ta coi là một điểm, toàn bộ khối lượng dồn vào chính giữa. Bình thật thì rộng bằng cái đĩa ăn, nhưng bề rộng ấy chỉ thêm một lượng nhỏ, ở khoảng cách nào cũng như nhau, nên ta bỏ qua. Khi ấy hai cái bình thêm vào $2\cdot5\cdot r^2$:

| Khoảng cách từ bình đến chốt, mét | 0,1 | 0,2 | 0,3 | 0,4 |
|---|---:|---:|---:|---:|
| Riêng hai bình | 0,1 | 0,4 | 0,9 | 1,6 |
| Hai bình và ván | 1,1 | 1,4 | 1,9 | 2,6 |

![Hình 5. Cái bàn nhìn từ trên. Vẫn hai bình ấy, gần chốt và xa chốt. Mũi tên cho thấy mỗi bình chạy nhanh bao nhiêu khi bàn quay nhanh như nhau.](figs/05-vi.svg)

![Hình 6. Khoảng cách và phần đóng góp của hai bình vào mômen quán tính. Xa gấp đôi thì phần đóng góp gấp bốn, xa gấp bốn thì gấp mười sáu.](figs/06-vi.svg)

Ông bán sữa không tin, cho đến khi tự mình ngồi lên bàn. Hai tay ông dang rộng, mỗi tay cầm một bình, và Oliver đẩy cho một cái. Được một lúc ông mỏi tay, bèn kéo hai bình về sát ngực. Lập tức cái bàn xoay tít cùng với ông như một con quay. Không ai đẩy thêm thì tích của $I$ với tốc độ quay giữ nguyên. Định luật cơ học này ta đành tin trước đã. Vậy khi $I$ giảm, tốc độ phải tăng. (Phần của chính ông trong $I$, ông không muốn ai tính cả.)

## Con đường đã đi

![Hình 7. Con đường từ hai cái bình trên cân đến cái bàn quay.](figs/07-vi.svg)

Khối lượng, khối tâm, mômen quán tính: cả ba lần ta đều cộng những phần nhỏ trên một cái sàn. Đứng cạnh $dA$ là $\rho$, hoặc $x\rho$, hoặc $r^2\rho$, riêng khối tâm thì cuối cùng còn chia cho khối lượng. Nhưng cái sàn nào ở đây cũng viết ra được, chỗ này một bức tường, chỗ kia một đường cong. Khi đã hết chóng mặt và đứng thẳng lại được, ông bán sữa đem ra tấm bản đồ cái hồ vẫn cho ông nước dùng. Ông muốn biết mặt hồ rộng bao nhiêu. Trên đời chẳng có công thức nào cho bờ hồ ấy. Khi chẳng ai viết ra được cái sàn thì lấy tích phân kiểu gì?

## Bí mật toán học

> **Khối lượng:** cho $D$ là một cái sàn có diện tích, và $\rho>0$ là mật độ liên tục trên đó. Khối lượng của $D$ là
>
> $$m=\iint_D\rho\,dA$$
>
> **Khối tâm:** là điểm $(\bar x;\ \bar y)$ với
>
> $$\bar x=\frac1m\iint_Dx\,\rho\,dA,\qquad\bar y=\frac1m\iint_Dy\,\rho\,dA$$
>
> **Đối xứng:** nếu $D$ và $\rho$ giữ nguyên khi đổi $x$ thành $-x$ thì $\bar x=0$.
>
> **Mômen quán tính:** nếu $r(x,y)$ là khoảng cách đến một trục cố định thì
>
> $$I=\iint_Dr(x,y)^2\,\rho\,dA$$
>
> Với một khối trong không gian, ta viết $\iiint$ và $dV$, và có thêm tọa độ thứ ba $\bar z$.

Cách đọc các ký hiệu: $\rho$ (rô) là khối lượng trên một đơn vị diện tích, còn trong không gian là khối lượng trong một đơn vị thể tích. Dấu gạch trên đầu trong $\bar x$ chỉ giá trị trung bình, và $\bar x$ đọc là "x gạch". Nếu $\rho$ ở đâu cũng như nhau thì $\rho$ giản ước mất trong $\bar x$ và $\bar y$, nên khối tâm chỉ phụ thuộc vào hình dạng. Khi vật quay với tốc độ góc $\omega$ (ômêga), động năng là $\frac12I\omega^2$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mật độ | Hai bình đầy, một bình nặng | Cho mỗi chỗ một sức nặng riêng |
| Khối lượng | Bốn dải của cái rương | Cộng mật độ nhân diện tích |
| Khối tâm | Khúc gỗ ở 0,8 và một ngón tay | Đỡ hoặc nhấc một vật |
| Đối xứng | Trục đối xứng của nửa cái nắp | Bớt được một tích phân |
| Mômen quán tính | Hai cái bình trên bàn quay | Biết một vật khó quay đến đâu |

## Thử nghĩ xem

1. Vì sao khúc gỗ không nằm ở chỗ mà hai bên nặng bằng nhau?
2. Hãy tìm khối tâm của một tam giác dày đều có các đỉnh $(0;\ 0)$, $(1;\ 0)$ và $(0;\ 1)$.
3. Nếu cái chốt của tấm ván vuông nằm ở một góc chứ không ở giữa nữa thì sao? Hãy tính $I$ của tấm ván khi không có bình nào.

::: {.answers}
**Lời giải.** 1. Một khối lượng ở xa khúc gỗ có tác dụng hơn một khối lượng bằng thế ở gần, vì điều quyết định là khối lượng nhân khoảng cách. Tại chỗ hai bên nặng bằng nhau, tuyết mới ở phía đông nằm xa hơn tuyết cũ ở phía tây, nên rương sẽ chúi về phía đông. 2. Diện tích là $\frac12$. Nhát cắt tại $x$ dài $1-x$, nên $\iint x\,dA=\int_0^1x(1-x)\,dx=\frac12-\frac13=\frac16$ và $\bar x=\frac16:\frac12=\frac13$. Tương tự, $\bar y=\frac13$. 3. Bây giờ $x$ và $y$ chạy từ $0$ đến $1$, và $\rho=6$. Khi đó $I=6\cdot(\frac13+\frac13)=4$, gấp bốn lần khi chốt ở giữa.
:::

## Ghi chú lịch sử

**Cân trước, chứng minh sau.** Mùa hè năm 1906, nhà ngữ văn cổ điển Johan Ludvig Heiberg tìm thấy một bản chép tay từ thế kỷ thứ mười, trong đó có tác phẩm "Phương pháp" của Archimedes. Ở đó Archimedes kể ông đã tìm ra nhiều kết quả của mình ra sao. Ông viết rằng có những điều ông thấy rõ trước nhờ một phương pháp cơ học, rồi sau đó mới phải chứng minh bằng hình học. Trong một tác phẩm khác, nói về sự cân bằng của các hình phẳng, ông tìm ra trọng tâm (với hình phẳng đồng chất thì cũng là khối tâm) của tam giác, của hình thang và của một mảnh parabol. Ông không có tích phân, nhưng ông đã hỏi khúc gỗ phải nằm ở đâu.

*Nguồn: MacTutor History of Mathematics, "Archimedes of Syracuse".*

**Cái đồng hồ cho người đi biển.** Năm 1656, Christiaan Huygens được cấp bằng sáng chế cho chiếc đồng hồ quả lắc đầu tiên. Ông mong rằng nhờ loại đồng hồ này mà người đi biển tìm được kinh độ của mình, và đồng hồ đã hai lần được đem ra biển thử, năm 1662 và năm 1686. Trong cuốn sách về đồng hồ quả lắc in năm 1673, ông còn bàn đến con lắc vật lý. Đó là cả một vật đung đưa, chứ không chỉ là một quả nặng nhỏ treo trên sợi dây. Khi ấy phần gần trục và phần xa trục phải cùng đung đưa với nhau, dù tốc độ khác nhau. Đó cũng là câu hỏi mà hai cái bình đặt ra cho ngón tay cái của Alice.

*Nguồn: MacTutor History of Mathematics, "Christiaan Huygens".*

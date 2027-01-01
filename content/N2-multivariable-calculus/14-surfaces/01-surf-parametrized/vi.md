---
title: Hai sợi chỉ trên vải
form: 2
quote: "Thất lạc một chiếc lều. Lần cuối nhìn thấy, lều còn ở ngay sau miếng vá cháu đang cầm."
by: "Oliver, trên tấm bảng cạnh đồng cỏ"
---

Oliver khâu miếng vá vào không khí, và cậu khâu rất cẩn thận.

Thứ bảy này ba trăm vị khách sẽ tới đồng cỏ dự tiệc, và từ sáng thứ hai bà Nell, người may buồm, đã ngồi may lều cho họ. Bà giắt hai bên tai hai cây bút chì, và tin sợi chỉ hơn tin con số. Chiếc lều đầu tiên đã dựng xong. Lều tròn, ở giữa có cột, và Oliver tìm thấy trên đó một lỗ thủng. Cậu đo xem lỗ thủng ở đâu: cách cột hai mét về phía đông, hai mét về phía bắc, cao hơn mặt cỏ nửa mét. Rồi cậu đi cắt miếng vá.

Không ai ngồi khâu trên mái, nên bà Nell hạ lều xuống, rồi kéo tấm vải vào bóng cây. Oliver cầm miếng vá quay lại và tìm ra ngay chỗ mình đã đo. Ở đó không còn vải nữa, nhưng cậu không để ý. Cậu giơ miếng vá giữa không khí, hai mét đông, hai mét bắc, cao nửa mét, và đâm kim qua ba lần mới nhận ra là sao mà dễ thế.

![Hình 1. Chỗ mà Oliver đã đo, lúc trước và lúc sau. Chiếc lều được cắt dọc qua cột và lỗ thủng.](figs/01-vi.svg)

Tấm vải nằm thành đống dưới bóng cây, lỗ thủng ở đâu đó trong đống ấy. Làm sao nói được lỗ thủng ở đâu, để lúc lều dựng, lúc vải nằm hay lúc gấp cất trong bao, câu nói ấy vẫn đúng?

## Hỏi sợi chỉ

"Hỏi sợi chỉ ấy," bà Nell bảo. Vải nào cũng dệt từ hai loại sợi: một loại chạy dọc, một loại chạy ngang, và qua mỗi chỗ trên vải có một sợi dọc và một sợi ngang. Trước khi may, bà Nell đã trải phẳng tấm vải này, chỗ đặt cột nằm chính giữa, rồi cứ mỗi mét luồn vào một sợi màu. Sợi xanh dương chạy theo hướng bắc và mang số $u$, là khoảng cách từ giữa vải tới sợi ấy về phía đông. Sợi cam chạy theo hướng đông và mang số $v$, là khoảng cách về phía bắc. Ở phía tây của chỗ chính giữa thì $u$ là số âm, ở phía nam thì $v$ là số âm. Chỗ nào nằm giữa hai sợi màu thì nhận số ở giữa, chẳng hạn $1{,}5$.

Lỗ thủng nằm trên sợi xanh dương số 2 và sợi cam số 2. Vậy địa chỉ của lỗ thủng trên vải là $(2;2)$, và tấm vải muốn đi đâu thì đi, địa chỉ cứ theo vải mà đi.

Thế khi lều đã dựng lên? Trong cuốn sổ mẫu của bà Nell có một dòng cho việc này. Cứ coi như tấm vải lại được trải phẳng trên cỏ, chỗ chính giữa nằm ở chân cột. Từ đó bà kéo mỗi chỗ của tấm vải thẳng lên, tới độ cao $4{,}5-\frac12(u^2+v^2)$. Đếm từ chân cột, lần lượt về đông, về bắc và lên cao, địa chỉ $(u;v)$ đi tới

$$\mathbf r(u;v)=\bigl(u;\ v;\ 4{,}5-\tfrac12(u^2+v^2)\bigr).$$

| Địa chỉ trên vải | $u^2+v^2$ | Chỗ trong không gian |
|---|---:|---|
| $(0;0)$, đỉnh cột | $0$ | $(0;0;4{,}5)$ |
| $(1;1)$ | $2$ | $(1;1;3{,}5)$ |
| $(1;2)$ | $5$ | $(1;2;2)$ |
| $(2;2)$, lỗ thủng | $8$ | $(2;2;0{,}5)$ |
| $(3;0)$, ở mép | $9$ | $(3;0;0)$ |

Tấm vải là một hình tròn bán kính $3$, nên $u^2+v^2$ nhiều nhất là $9$, và ở mép thì độ cao bằng $0$: ở đó lều được ghim xuống cỏ.

![Hình 2. Cũng những sợi chỉ ấy trên tấm vải và trên chiếc lều. Lỗ thủng ở chỗ sợi xanh dương số 2 gặp sợi cam số 2, và lúc nào cũng ở đó.](figs/02-vi.svg)

Muốn vậy thì vải phải giãn ra. Từ chính giữa tới mép, tấm vải trên cỏ dài $3$ mét, còn trên lều thì chỉ riêng sợi dây căng thẳng từ đỉnh xuống mép đã dài $\sqrt{3^2+4{,}5^2}\approx5{,}4$ mét. Vải của bà Nell được dệt thưa chính là để giãn được như thế. Phải trả tiền cho bao nhiêu vải, đó là chuyện của thứ tư. Hôm nay quy tắc chỉ nói mỗi chỗ đi tới đâu.

Một mảnh vải phẳng, cùng với một quy tắc đưa từng chỗ của mảnh vải ấy vào không gian, gọi là một **mặt tham số hóa**. Hai số $u$ và $v$ là các **tham số**. Chữ "mặt" ở đây nghĩa là bề mặt, chỉ riêng lớp vải, coi như không có bề dày, và không kể khoảng trống dưới lều.

## Con bọ rùa trên sợi chỉ

Trên sợi cam số 2, ngay chỗ lỗ thủng, có một con bọ rùa đang đậu. Nó bò dọc theo sợi chỉ về phía đông. Khi $v$ giữ nguyên bằng $2$ và chỉ có $u$ thay đổi, chỉ còn một số được thay đổi, và đó là một đường đi trong không gian như ở Chương 3, trong đó $u$ đóng vai thời gian. Độ cao trên sợi này là $4{,}5-\frac12(u^2+4)=2{,}5-\frac12u^2$.

Lúc rời lỗ thủng, con bọ chuyển động thế nào? Cứ thêm một mét ở $u$ thì nó đi về đông một mét, còn về phía bắc thì vẫn thế. Lên hay xuống bao nhiêu thì phải thử:

| $u$ | Độ cao $2{,}5-\frac12u^2$ | Độ cao thay đổi, kể từ $u=2$ | Thay đổi tính cho mỗi mét của $u$ |
|---:|---:|---:|---:|
| $2$ | $0{,}5$ | | |
| $2{,}1$ | $0{,}295$ | $-0{,}205$ | $-2{,}05$ |
| $2{,}01$ | $0{,}47995$ | $-0{,}02005$ | $-2{,}005$ |

Cột cuối muốn gần $-2$ bao nhiêu cũng được, và đúng là $2{,}5-\frac12u^2$ có độ dốc $-u$, tức là $-2$ khi $u=2$. Vậy trên sợi cam, vận tốc ở lỗ thủng là $(1;0;-2)$. Cũng tính như thế, con bọ nào bò về phía bắc trên sợi xanh dương số 2 thì có vận tốc $(0;1;-2)$. Người ta viết hai mũi tên ấy là $\mathbf r_u$ và $\mathbf r_v$: chữ nhỏ ghi tên con số đang chạy, trong lúc con số kia đứng đợi.

![Hình 3. Hai sợi chỉ qua lỗ thủng, mỗi sợi có mũi tên vận tốc của mình. Trên chiếc lều, các mũi tên được vẽ ngắn đi một nửa. Bên phải là riêng sợi cam.](figs/03-vi.svg)

Cả hai mũi tên đều cắm xuống dưới mặt cỏ. Mũi tên vận tốc cho biết sau một đơn vị thời gian ta sẽ ở đâu nếu cứ giữ nguyên vận tốc, còn dọc đường có gặp đất hay không thì mũi tên không biết.

Con bọ nào bò chéo qua tấm vải thì $u$ và $v$ cùng thay đổi. Nếu mỗi giây $u$ thêm $a$ và $v$ thêm $b$ thì vận tốc trong không gian là $a\,\mathbf r_u+b\,\mathbf r_v$: đó là quy tắc đạo hàm của hàm hợp ở Chương 5, cộng phần đóng góp của từng con số lại. Lấy $a=1$, $b=-1$ thì được $(1;-1;0)$, và trong khoảnh khắc ấy con bọ không lên cũng không xuống. Vậy chỉ cần hai mũi tên này là đủ cho mọi lối đi trên vải qua chỗ ấy.

## Mười hai chiếc khuy cho quả bóng

Chiếc lều thứ hai dành cho các em bé, hình quả bóng, bán kính $2$. Lần này tấm vải là một hình chữ nhật, và hai con số là hai góc, như trên quả cầu ở Chương 11. Góc nghiêng $\varphi$ (chữ Hy Lạp, đọc là phi) cho biết ta đã ngả ra khỏi hướng thẳng đứng bao nhiêu, từ $0°$ đến $180°$. Góc quay $\theta$ (đọc là têta) cho biết ta đã đi vòng quanh bao nhiêu, từ $0°$ đến $360°$. Ở góc nghiêng $\varphi$, tính từ tâm quả bóng, ta ở độ cao $2\cos\varphi$ và cách đường thẳng của cột một khoảng $2\sin\varphi$. Góc quay chia khoảng ấy ra thành phần phía đông và phần phía bắc:

$$\mathbf r(\varphi;\theta)=(2\sin\varphi\cos\theta;\ 2\sin\varphi\sin\theta;\ 2\cos\varphi).$$

Oliver được giao việc trang trí. Cậu đính mười hai chiếc khuy dọc mép trên của hình chữ nhật, chiếc nọ cách đều chiếc kia, và ngắm hàng khuy rất hài lòng. Rồi bà Nell kéo tấm vải lên thành quả bóng. Ở $\varphi=0$ thì sin bằng $0$, nên góc quay là bao nhiêu thì quy tắc cũng cho $(0;0;2)$. Cả mười hai chiếc khuy chồng lên nhau ở một điểm.

![Hình 4. Hình chữ nhật và quả bóng. Cả mép cam trở thành một điểm, còn hai mép đen đậm gặp nhau thành một đường.](figs/04-vi.svg)

Mép trái và mép phải cũng gặp nhau, vì quay đủ một vòng thì về chỗ cũ: đó là đường may. Vậy ở mép vải, nhiều địa chỉ có thể cùng đến một chỗ. Bên trong hình chữ nhật thì không có chuyện ấy, và ở đó mỗi chỗ của quả bóng chỉ có một địa chỉ. Cũng như ở Chương 11, ở mép thì được phép như thế. Mép vải, trong sách gọi là **biên**, rất mảnh, và khi đo thì không đáng kể.

Phần lớn lều của bà Nell được làm như quả bóng. Bà vẽ một đường bên cạnh cột, mỗi chỗ trên đường cách cột một khoảng $g$ và ở độ cao $h$, rồi quay đường ấy quanh cột. Chỗ nhận được là $(g\cos\theta;\ g\sin\theta;\ h)$. Hàng khuy của Oliver là chuyện xảy ra khi $g$ bằng $0$.

| Tấm vải | Đường cạnh cột: $g$ và $h$ | Con số trên đường ấy |
|---|---|---|
| Quả bóng bán kính $2$ | $2\sin\varphi$ và $2\cos\varphi$, nửa đường tròn | $\varphi$ từ $0°$ đến $180°$ |
| Bức tường tròn | $2$ và $s$, một đường thẳng đứng | $s$ từ $0$ đến $2$ |
| Cái nón | $s$ và $2-s$, một đường chéo | $s$ từ $0$ đến $2$ |
| Chiếc lốp | $3+\cos s$ và $\sin s$, một đường tròn bên cạnh cột | $s$ đủ một vòng |

![Hình 5. Bốn đường bên cạnh cột, và thứ nhận được khi quay từng đường. Bức tường để hở ở trên và ở dưới.](figs/05-vi.svg)

Lều có góc cạnh, như cái hộp, thì may từ nhiều mảnh. Mỗi mảnh có hai con số riêng, và miễn là số mảnh hữu hạn thì được phép làm thế.

::: {.verse}
**Hàng khuy**

| Khuy tròn thẳng tắp một hàng,
| Mười hai chiếc cách rõ ràng từng gang.
| Kéo lên, vải cuộn nhẹ nhàng,
| Cả dàn khuy rủ nhau sang đỉnh lều.
| Đỉnh lều quay ít quay nhiều
| Vẫn y một chỗ, khuy đều chồng nhau.
:::

## Chiếc lều hóa sợi thừng

Sau đó Oliver tự viết một quy tắc. Có hai con số đàng hoàng: $(u+v;\ u+v;\ 0)$. Bà Nell đọc xong, một tay cầm chỗ vải có địa chỉ $(1;2)$, tay kia cầm chỗ $(2;1)$, và đem cả hai tới $(3;3;0)$. Rồi bà làm thế với những chỗ khác. Cả hình vuông bằng vải dồn hết lên một đường thẳng, trông như một sợi thừng.

![Hình 6. Hình vuông bằng vải theo quy tắc của Oliver. Mọi chỗ trên vải đều tới cùng một đường thẳng.](figs/06-vi.svg)

"Nhưng nó có hai con số mà," Oliver nói.

Đúng là có hai. Nhưng hãy nhìn hai mũi tên vận tốc. Cho $u$ chạy thì chỗ ấy đi theo $(1;1;0)$. Cho $v$ chạy thì cũng lại là $(1;1;0)$. Trong không gian hai sợi chỉ đi cùng một lối, nên con bọ nào muốn rời đường thẳng cũng không có sợi nào đưa nó đi.

Ở lỗ thủng, hai mũi tên là $(1;0;-2)$ và $(0;1;-2)$, và không mũi tên nào là bội của mũi tên kia. Chỗ nào hai mũi tên khác phương nhau thì quanh đó vải trải rộng thật sự, và mọi cách làm của bà Nell tuần này đều dùng được. Chỗ nào hai mũi tên nằm trên một đường thẳng thì chỉ nhìn mũi tên không thể biết vải ra sao. Có khi đó là sợi thừng. Cũng có khi vải vẫn trải rộng đàng hoàng, chỉ là các con số không may, như ở chỗ có mười hai chiếc khuy. Lúc ấy phải xem bằng cách khác.

## Con đường đã đi

![Hình 7. Từ một chỗ giữa trời tới hai mũi tên trên vải.](figs/07-vi.svg)

Oliver vào chỗ bóng cây, lần theo sợi xanh dương số 2 và sợi cam số 2 trong đống vải, rồi khâu miếng vá vào nơi hai sợi gặp nhau, lần này kim đâm nặng tay hơn hẳn. Rồi cột dựng lên. Cậu đo lại. Miếng vá ở hai mét đông, hai mét bắc, cao nửa mét, đúng chỗ cậu đã khâu buổi sáng.

Giờ mỗi chỗ trên vải có hai mũi tên, và hai mũi tên ấy cùng nhau cho biết vải nằm thế nào ở đó. Bà Nell thấy hai mũi tên là quá nhiều. Bà muốn chống đúng một cây sào vào vải sao cho sào không trượt về phía nào. Cây sào ấy phải chỉ theo hướng nào?

## Bí mật toán học

> **Mặt tham số hóa.** Cho $D$ là một miền đóng và bị chặn của mặt phẳng, và $\mathbf r(u;v)=(x(u;v);\,y(u;v);\,z(u;v))$ là một quy tắc có các đạo hàm riêng liên tục trên $D$ và trên một vùng rộng hơn $D$ một chút. Mặt là tập hợp mọi điểm $\mathbf r(u;v)$ với $(u;v)\in D$. Các số $u$, $v$ gọi là **tham số**.
>
> Theo định nghĩa này thì sợi thừng của Oliver cũng được tính là mặt. Điểm mà ở đó $\mathbf r_u$ và $\mathbf r_v$ khác phương nhau gọi là **điểm chính quy**. Sợi thừng không có điểm chính quy nào.
>
> **Đường tọa độ.** Khi một tham số giữ nguyên, $\mathbf r$ chạy trên một đường cong. Vận tốc của hai đường cong qua một điểm là $\mathbf r_u=\dfrac{\partial\mathbf r}{\partial u}$ và $\mathbf r_v=\dfrac{\partial\mathbf r}{\partial v}$.
>
> **Đồ thị** của hàm số $f$: $\mathbf r(x;y)=(x;y;f(x;y))$.
>
> **Mặt tròn xoay**, với $g\ge0$: $\mathbf r(s;\theta)=(g(s)\cos\theta;\ g(s)\sin\theta;\ h(s))$, $0\le\theta\le2\pi$.
>
> **Mặt cầu** bán kính $a$: $\mathbf r(\varphi;\theta)=(a\sin\varphi\cos\theta;\ a\sin\varphi\sin\theta;\ a\cos\varphi)$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$.

Hãy đọc $\mathbf r(u;v)$ là "nơi mà địa chỉ $(u;v)$ đi tới". Dấu $\in D$ nghĩa là "thuộc $D$", còn $\partial\mathbf r/\partial u$ là độ dốc của từng con số trong ba con số khi $v$ đứng yên, như ở Chương 4. Ở đây $2\pi$ là một vòng đầy, $360°$, và $\pi$ là nửa vòng. Trong truyện, góc thường ghi bằng độ cho dễ hình dung. Trong các công thức của chương này, hễ tính đạo hàm hay tích phân thì góc tính bằng radian: chỉ khi ấy đạo hàm của sin mới là cos. Chiếc lều hình hộp gồm nhiều mặt như thế may liền nhau ở mép. Mặt của chiếc lốp có tên là **mặt xuyến**.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tham số | Địa chỉ của lỗ thủng trên vải | Nói một chỗ ở đâu, dù vải nằm thế nào |
| Quy tắc $\mathbf r(u;v)$ | Vải kéo lên, con số đi theo | Mô tả chiếc lều bằng một mảnh phẳng |
| Vận tốc $\mathbf r_u$, $\mathbf r_v$ | Mỗi sợi chỉ một con bọ rùa | Biết mọi hướng đi dọc theo vải |
| Mép | Mười hai chiếc khuy ở một điểm | Cho phép có đỉnh hoặc đường may ở mép |
| Quay một đường | Một đường vẽ cạnh cột | Làm ra quả bóng, bức tường, cái nón, chiếc lốp |
| Hai phương khác nhau | Sợi thừng của Oliver | Biết chắc quanh đó vải trải rộng thật sự |

## Thử nghĩ xem

1. Trên chiếc lều đang dựng, chỗ có địa chỉ $(-1;2)$ nằm ở đâu? Chỗ ở mép nằm đúng về phía bắc của cột thì có địa chỉ nào?
2. Quy tắc $(2\cos\theta;\ 2\sin\theta;\ s)$ cho một bức tường tròn. Nếu $\theta$ chạy từ $0°$ tới $720°$ thay vì $360°$ thì ta được gì?
3. Vì sao không ai mô tả được cả chiếc lều quả bóng bằng một đồ thị, tức là một độ cao $f(x;y)$ cho mỗi chỗ trên mặt đất?

::: {.answers}
**Lời giải.** 1. Tổng các bình phương là $1+4=5$, nên độ cao là $4{,}5-2{,}5=2$, và chỗ ấy là $(-1;2;2)$. Chỗ ở mép phía bắc có địa chỉ $(0;3)$, vì ở mép độ cao bằng $0$: dựng lều lên, chỗ ấy vẫn nằm nguyên trên cỏ. 2. Vẫn bức tường ấy, nhưng mỗi chỗ giờ có hai địa chỉ trở lên, và vải ở đó gấp đôi. Với hình dạng thì không sao. Ai đếm vải thì sẽ đếm hai lần. 3. Phía trên và phía dưới điểm $(1;0)$ của mặt phẳng qua tâm, quả bóng có hai chỗ, ở độ cao $\sqrt3$ và $-\sqrt3$. Đồ thị ở đó chỉ có một độ cao. Phải dùng hai đồ thị, hoặc dùng hai góc.
:::

## Ghi chú lịch sử

**Lễ tạ thần vì một chiếc lốp.** Hình chiếc lốp của bà Nell đã được nghiên cứu từ rất lâu. Proclus, một tác giả Hy Lạp viết về hình học, kể về một người tên là Perseus, người tìm ra những đường cong hiện ra khi cắt chiếc lốp song song với trục của lốp. Proclus mô tả chính cái mặt ấy đúng như cách bà Nell làm: quay một đường tròn quanh một đường thẳng nằm trong mặt phẳng của đường tròn ấy. Người ta kể Perseus đã viết một bài thơ về phát hiện của mình, trong đó ông dâng lễ vật lên các vị thần. Không ai biết ông sống ở đâu. Các nhà sử học cho rằng ông sống sau Euclid, cách đây hơn hai nghìn năm. Câu thơ "ba đường cong trên năm lát cắt" của ông nghĩa là gì thì đến nay vẫn còn bàn.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Perseus", MacTutor History of Mathematics.*

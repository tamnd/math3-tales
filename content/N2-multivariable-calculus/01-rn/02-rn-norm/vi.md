---
title: Căn nhà gỗ ở giữa
form: 2
quote: "ĐƯỜNG TẮT. Có súp nóng. Xin quý khách đừng mang dây theo."
by: "Biển treo trước một quán ăn có ván trượt"
---

Trong vùng núi này có một quán ăn đặt trên hai thanh ván trượt như xe trượt tuyết, tên quán là Đường Tắt. Chủ quán thuê vẽ biển trước, rồi mới đi tìm chỗ đặt quán. Đã mười một năm nay ông kéo quán khắp sườn núi, vì muốn đặt nó vào đúng chỗ mà đi xuyên qua phòng ăn thì ngắn hơn đi vòng bên ngoài.

Bà Sevlumma, người vẽ bản đồ vùng núi, đã lặn lội ra tận quán này nhiều lần, và lần nào vẽ xong cũng phải tẩy. Thế là bà nhờ Alice và Oliver đi hỏi xem chủ quán định ở đâu. Ông đáp rằng bao giờ tấm biển nói đúng thì ông ở lại.

Mùa thu này ông đang thử con đường từ giếng tới trạm hải quan. Bên con đường ấy có chỗ nào làm cho tấm biển nói đúng không? Còn nếu không có, thì làm sao biết chắc mà khỏi phải kéo quán đi khắp vùng?

## Độ dài của một chuyến đi

Trước hết phải biết chính con đường dài bao nhiêu. Trên bản đồ của bà Sevlumma, giếng ở $(1;2)$ và trạm hải quan ở $(4;6)$. Số thứ nhất đếm ô về phía đông, số thứ hai đếm ô về phía bắc, mỗi ô rộng một trăm mét. Lấy đó trừ đây, ta được chuyến đi $(3;4)$: ba ô đông, bốn ô bắc.

Oliver bảo thế là bảy. Đúng là bảy, nếu đi hết phía đông rồi mới rẽ lên bắc. Nhưng một sợi dây căng từ đầu này tới đầu kia thì cắt qua góc. Đông và bắc vuông góc với nhau, nên định lý Pythagoras cho ta độ dài: $\sqrt{3^2+4^2}=\sqrt{25}=5$.

Trên sườn dốc còn có số thứ ba. Chuyến đi từ cây thông tới mỏ đá là $(-1;-2;1)$. Trên bản đồ phẳng nó dài $\sqrt{1+4}=\sqrt5$. Sau đó nó lên cao $1$ ô, lại theo một góc vuông, và ta dùng Pythagoras lần thứ hai: $\sqrt{5+1}=\sqrt6$. Cứ thêm một con số thì dưới dấu căn có thêm một bình phương.

![Hình 1. Hai con số thì dùng Pythagoras một lần, ba con số thì hai lần. Với bốn con số, ta chỉ còn phép cộng.](figs/01-vi.svg)

| Chuyến đi | Các bình phương | Độ dài |
|---|---|---:|
| Từ giếng tới trạm hải quan, $(3;4)$ | $9+16=25$ | $5$ |
| Từ cây thông tới mỏ đá, $(-1;-2;1)$ | $1+4+1=6$ | khoảng $2{,}449$ |
| Số bao của bốn con la, từ thứ Hai sang thứ Ba, $(1;-2;0;2)$ | $1+4+0+4=9$ | $3$ |

Với dòng cuối bảng thì không ai vẽ được tam giác nào. Bốn con la chở thêm một bao, bớt hai bao, vẫn như cũ và thêm hai bao, còn sự thay đổi ấy là một chuyến đi có bốn con số. Ta cứ làm tiếp đúng cách cũ và *gọi* kết quả là độ dài của nó. Với một bộ số $\mathbf x$ bất kỳ, độ dài này viết là $\lVert\mathbf x\rVert$ và gọi là **chuẩn** của $\mathbf x$. Chữ "chuẩn" ở đây không có nghĩa là đúng mẫu, đúng mực. Nó chỉ là độ dài.

Bình phương thì hết dấu trừ, nên đường về dài bằng đường đi. Chuyến đi kéo giãn $2$ lần thì dài gấp đôi. Và chỉ có chuyến đi $(0;0;\dots;0)$, tức là đứng yên tại chỗ, mới có độ dài $0$. Đến đây con số này giống hệt một độ dài. Nhưng đã là độ dài thì còn phải có một tính chất nữa, chính cái tính chất mà chủ quán đã chống lại suốt mười một năm.

## Ba chỗ cho một cái quán

Khách ăn ở quán thì đi từ giếng tới quán, rồi từ quán tới trạm hải quan. Alice tính cả hai chặng cho ba chỗ đặt quán.

| Quán ở | Chặng tới quán | Chặng rời quán | Tổng cộng |
|---|---|---|---:|
| $(4;2)$ | $(3;0)$, dài $3$ | $(0;4)$, dài $4$ | $7$ |
| $(2;5)$ | $(1;3)$, dài $\sqrt{10}\approx3{,}162$ | $(2;1)$, dài $\sqrt5\approx2{,}236$ | khoảng $5{,}398$ |
| $(2{,}5;4)$ | $(1{,}5;2)$, dài $2{,}5$ | $(1{,}5;2)$, dài $2{,}5$ | $5$ |

![Hình 2. Con đường thẳng và lối đi qua quán ở ba chỗ. Chỗ thứ ba nằm ngay trên con đường.](figs/02-vi.svg)

Ở chỗ thứ ba, quán đứng đúng trên con đường thẳng. Đi xuyên phòng ăn không ngắn hơn, nhưng cũng không dài hơn. Chủ quán cảm động đến mức hôm ấy múc súp không lấy tiền.

::: {.verse}
**Quán Đường Tắt**

| Quán nằm trên ván trượt dài,
| Bao năm kéo khắp sườn ngoài, dốc trong.
| Ghé vào thì phải đi vòng,
| Dây qua cửa quán đừng hòng ngắn hơn.
| Ngày vui, tuyết mịn, đường trơn,
| Đặt ngay giữa lối, chẳng hơn tấc nào.
| Thắp đèn, treo biển, mời vào:
| "Quán tôi không ngắn, nhưng nào có xa!"
:::

Ba chỗ chưa phải là mọi chỗ. Biết đâu chỗ đúng lại nằm sau quả đồi kế tiếp. Muốn chắc cho tất cả cùng một lúc, ta cần một lý do.

## Hai cái bóng trên đường

Hãy đặt quán ở $(2;5)$ và coi hai chặng đường là hai cây sào nằm trên tuyết. Chiều xuống, mặt trời thấp, và ánh sáng chạy là là trên mặt tuyết. Cho ánh sáng ấy chiếu từ bên cạnh, vuông góc với con đường thẳng. Hai cây sào nằm chắn lối, nên mỗi cây in một cái bóng lên mặt đường. Bóng thứ nhất bắt đầu ở giếng. Nó dừng ở đâu thì bóng thứ hai bắt đầu ở đó, và bóng thứ hai dừng ở trạm hải quan. Vậy hai cái bóng gộp lại dài đúng bằng con đường: $3$ và $2$, còn con đường là $5$.

![Hình 3. Tấm bản đồ xoay cho con đường nằm ngang. Ánh sáng chạy trên mặt tuyết, vuông góc với con đường. Cây sào thứ nhất dài khoảng 3,162, bóng dài 3. Cây thứ hai dài khoảng 2,236, bóng dài 2. Ở quán, hai cây sào làm thành góc 135°, còn người khách đi dọc cây thứ nhất tới đó thì phải rẽ 45°.](figs/03-vi.svg)

Chiếu sáng kiểu ấy thì bóng không bao giờ dài hơn sào. Cây sào, cái bóng và đoạn nối hai đầu của chúng làm thành một tam giác vuông, và Pythagoras bảo rằng: sào bình phương bằng bóng bình phương cộng đoạn nối bình phương. Với cây thứ nhất là $10=9+1$, với cây thứ hai là $5=4+1$. Đoạn nối có thể bằng $0$, nhưng bình phương của nó thì không thể nhỏ hơn $0$.

Như vậy hai cây sào gộp lại ít nhất cũng dài bằng hai cái bóng, mà hai cái bóng thì phủ kín con đường. Dù quán đứng ở đâu, lối đi qua quán cũng không ngắn hơn. Nếu quán nằm phía sau giếng, chẳng hạn ở $(0{,}4;1{,}2)$, thì bóng thứ nhất chạy ngược và ta tính nó là $-1$. Bóng thứ hai là $6$, và $-1+6$ vẫn là $5$, nhưng khách thì phải đi $1+6=7$.

Khi nào đi qua quán cũng không dài hơn? Khi mỗi cây sào nằm gọn trong bóng của chính nó và không bóng nào chạy ngược. Lúc ấy quán ở ngay trên đường, giữa hai đầu. Đó là ngày vui trong bài thơ, và không có ngày nào vui hơn được nữa.

## Tính cái bóng mà không cần ánh sáng

Không ai chiếu đèn vào số bao của bốn con la được. Nhưng độ dài của bóng thì tính được. Nhân đông với đông, nhân bắc với bắc, rồi cộng lại. Con số ấy là **tích vô hướng**, viết bằng một dấu chấm. (Trong tủ sách này, ta đã gặp nó ở tập A1, *Xứ sở của những mũi tên*, Chương 1.) Sau đó chia cho độ dài con đường:

$$\frac{(1;3)\cdot(3;4)}{5}=\frac{3+12}{5}=3,\qquad\frac{(2;1)\cdot(3;4)}{5}=\frac{6+4}{5}=2$$

Vì sao phép tính này cho ra cái bóng? Hãy bình phương từng số của tổng $\mathbf x+\mathbf y$. Nếu $x$ và $y$ là hai số đứng ở cùng một vị trí thì ở đó ta được $x^2+2xy+y^2$. Cộng tất cả các vị trí lại:

$$\lVert\mathbf x+\mathbf y\rVert^2=\lVert\mathbf x\rVert^2+2\,\mathbf x\cdot\mathbf y+\lVert\mathbf y\rVert^2.$$

Gặp góc vuông, Pythagoras đòi phần ở giữa phải biến mất. Vì thế **hai chuyến đi vuông góc với nhau khi và chỉ khi tích vô hướng của chúng bằng $0$.** Giờ hãy thử lại bóng thứ nhất. Nó chiếm $3$ trong $5$ phần của con đường, tức là chuyến đi $\frac35(3;4)=(1{,}8;2{,}4)$. Từ đầu bóng tới đầu sào là $(1;3)-(1{,}8;2{,}4)=(-0{,}8;0{,}6)$, và tích vô hướng của đoạn này với con đường là $-2{,}4+2{,}4=0$. Đoạn nối vuông góc với con đường, y như ánh sáng.

![Hình 4. Cây sào thứ nhất bằng cái bóng của nó cộng một đoạn vuông góc với con đường. Ở đây cây sào được vẽ từ $(0;0)$, vì chuyến đi bắt đầu từ đâu cũng được.](figs/04-vi.svg)

Phép tính ấy dùng được cho hai bộ số $\mathbf x$ và $\mathbf y$ bất kỳ, miễn là $\mathbf y$ khác $\mathbf 0$. Bóng của $\mathbf x$ là chuyến đi $t\,\mathbf y$ với $t=\mathbf x\cdot\mathbf y/\lVert\mathbf y\rVert^2$. Với cây sào thứ nhất, tích vô hướng là $15$, con đường bình phương là $25$, và $15/25=\frac35$. Phần còn lại, tức là đoạn nối, là $\mathbf r=\mathbf x-t\,\mathbf y$. Tích vô hướng của nó với $\mathbf y$ là $\mathbf x\cdot\mathbf y-t\,\lVert\mathbf y\rVert^2=0$, nên với cái bóng $t\,\mathbf y$ cũng bằng $0$. Bây giờ hãy đặt cái bóng và đoạn nối vào công thức ở trên. Phần ở giữa biến mất, chỉ còn sào bình phương, bóng bình phương và đoạn nối bình phương:

$$\lVert\mathbf x\rVert^2=\lVert t\,\mathbf y\rVert^2+\lVert\mathbf r\rVert^2.$$

Vậy với các bộ số, bóng cũng không dài hơn sào. Bóng có độ dài $\lvert\mathbf x\cdot\mathbf y\rvert/\lVert\mathbf y\rVert$. (Hai vạch bỏ đi dấu trừ, dấu này xuất hiện khi bóng chạy ngược.) Nhân với $\lVert\mathbf y\rVert$, ta được

$$\lvert\mathbf x\cdot\mathbf y\rvert\le\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert.$$

Đó là **bất đẳng thức Cauchy-Schwarz**. Ta chỉ dùng phép tính, không dùng hình vẽ, nên nó đúng cho bốn con la và cho cả một nghìn con. Hai vế chỉ bằng nhau khi đoạn nối là $\mathbf 0$, mà như vậy thì bộ số này là một bội của bộ số kia.

Nhờ nó, nỗi buồn của chủ quán lan sang mọi bộ số: với bộ số nào cũng không có đường tắt. Trong công thức có phần ở giữa, $2\,\mathbf x\cdot\mathbf y$ nhiều nhất là $2\lVert\mathbf x\rVert\lVert\mathbf y\rVert$. Vậy vế trái nhiều nhất là $(\lVert\mathbf x\rVert+\lVert\mathbf y\rVert)^2$, và $\lVert\mathbf x+\mathbf y\rVert\le\lVert\mathbf x\rVert+\lVert\mathbf y\rVert$. Đó là **bất đẳng thức tam giác**, và giờ thì chuẩn đã xứng đáng được gọi là độ dài.

## Tích vô hướng còn cho biết gì nữa

Lấy một cây sào dài $1$ và xoay nó dần khỏi con đường, cái bóng sẽ ngắn dần. Độ dài của bóng ấy, kể cả dấu, là cosin của góc.

![Hình 5. Một cây sào dài 1 ở bốn góc, và cái bóng của nó trên đường.](figs/05-vi.svg)

Sào dài hơn thì chia cho cả hai độ dài. Hai chặng đường qua quán, $(1;3)$ và $(2;1)$, có tích vô hướng $5$, còn hai độ dài nhân với nhau được $\sqrt{10}\cdot\sqrt5=\sqrt{50}\approx7{,}071$. Cosin là $5/7{,}071\approx0{,}707$, và góc là 45°. Nhưng trong Hình 3, góc ở quán là góc tù, tới 135° kia mà! Góc giữa hai chuyến đi được đo khi cả hai mũi tên bắt đầu từ cùng một chỗ. Còn ở quán, cây sào thứ nhất kết thúc đúng chỗ cây thứ hai bắt đầu, và 45° là góc mà người khách phải rẽ.

Theo Cauchy-Schwarz, thương này nằm giữa $-1$ và $1$ với hai bộ số bất kỳ khác $\mathbf 0$. Thế nên những lần thay đổi số bao cũng có góc. "Mỗi con thêm một bao", $(1;1;1;1)$, và "hai con sau đưa hai con trước mỗi con một bao", $(1;1;-1;-1)$, có tích vô hướng $1+1-1-1=0$. Chúng vuông góc với nhau.

Bất đẳng thức này còn là một lời hứa. Giả sử bạn chỉ nghe rằng lần thay đổi của bốn con la có độ dài $3$. Khi ấy tổng số bao có thể thay đổi nhiều nhất bao nhiêu? Tổng là tích vô hướng với $(1;1;1;1)$, mà bộ số này dài $\sqrt4=2$. Vậy nhiều nhất là $2\cdot3=6$ bao, và được đúng $6$ khi mỗi con la thêm $1{,}5$ bao.

![Hình 6. Ba lần thay đổi cùng có độ dài 3, và ảnh hưởng của chúng tới tổng số bao.](figs/06-vi.svg)

**Khoảng cách** giữa hai nơi là độ dài của chuyến đi từ nơi này sang nơi kia. Trong mỗi $\mathbb R^n$, tức là tập hợp mọi bộ $n$ số, khoảng cách luôn tuân theo ba quy tắc.

| Quy tắc của khoảng cách | Ở quán ăn |
|---|---|
| Không bao giờ nhỏ hơn $0$, và chỉ bằng $0$ khi đi từ một nơi tới chính nơi đó | Ai ngồi yên tại bàn thì đỡ mòn giày |
| Đi và về bằng nhau | Khách ra về dọc theo đúng sợi dây lúc tới |
| Đi qua một nơi thứ ba thì không ngắn hơn | Tấm biển nói sai |

Còn một điều sau này sẽ có ích. Bình phương của từng con số đều nằm trong tổng ở dưới dấu căn. Cho nên không con số nào của chuyến đi lớn hơn độ dài của nó, và hai nơi đã gần nhau thì gần nhau ở từng tọa độ.

## Con đường đã đi

![Hình 7. Từ các bình phương tới lời hứa. Cái bóng là bước không cần tới hình vẽ.](figs/07-vi.svg)

Chủ quán hạ tấm biển xuống, và dưới tên quán ông sơn thêm một dòng: *Hôm nào may thì không dài hơn.* Giáo sư Abel viết vào mặt sau tờ tính tiền cũ:

::: {.verse}
**Cây sào và cái bóng**

| Nắng soi vuông góc mặt đường,
| Bóng sào chẳng dám phô trương hơn sào.
| Đường vòng hai bóng ghép vào,
| Phủ vừa đường thẳng, khúc nào cũng che.
| Nghìn con số cũng một bề:
| Bình phương, cộng lại, chớ hề quên căn.
| Kéo bao nhiêu dặm nhọc nhằn,
| Quán về giữa lối, băn khoăn hết rồi.
:::

Thế là bà Sevlumma có thể ghi số $5$ bên con đường. Nhưng trước trạm hải quan có con la sáng nay vừa thồ hành từ giếng về cho chủ quán. Nó đi giữa những bức tường đá, lúc sang đông, lúc lên bắc, và nó đếm được bảy. Ai bảo là năm?

## Bí mật toán học

> **Chuẩn** (chuẩn Euclid, độ dài) của bộ số $\mathbf x$ trong $\mathbb R^n$: $\lVert\mathbf x\rVert=\sqrt{\mathbf x\cdot\mathbf x}=\sqrt{x_1^2+\dots+x_n^2}$. Chuẩn chỉ bằng $0$ khi $\mathbf x=\mathbf 0$, và $\lVert c\,\mathbf x\rVert=\lvert c\rvert\,\lVert\mathbf x\rVert$ với mỗi số $c$.
>
> **Bất đẳng thức Cauchy-Schwarz** (còn gọi là bất đẳng thức Bunhiacopxki): $\lvert\mathbf x\cdot\mathbf y\rvert\le\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert$. Dấu bằng xảy ra khi và chỉ khi một trong hai bộ số là bội của bộ số kia.
>
> **Góc:** với $\mathbf x,\mathbf y\ne\mathbf 0$, góc $\alpha$ từ 0° đến 180° giữa chúng có $\cos\alpha=\dfrac{\mathbf x\cdot\mathbf y}{\lVert\mathbf x\rVert\,\lVert\mathbf y\rVert}$. Góc ấy vuông khi và chỉ khi $\mathbf x\cdot\mathbf y=0$.
>
> **Bất đẳng thức tam giác:** $\lVert\mathbf x+\mathbf y\rVert\le\lVert\mathbf x\rVert+\lVert\mathbf y\rVert$.
>
> **Khoảng cách** giữa hai điểm $\mathbf p$ và $\mathbf q$: $d(\mathbf p,\mathbf q)=\lVert\mathbf q-\mathbf p\rVert$. Luôn có $d(\mathbf p,\mathbf q)\ge0$, chỉ bằng $0$ khi $\mathbf p=\mathbf q$; có $d(\mathbf p,\mathbf q)=d(\mathbf q,\mathbf p)$; và $d(\mathbf p,\mathbf q)\le d(\mathbf p,\mathbf r)+d(\mathbf r,\mathbf q)$ với mỗi điểm thứ ba $\mathbf r$.

Hai vạch đơn trong $\lvert c\rvert$ là giá trị tuyệt đối, bỏ dấu trừ của một số; hai vạch kép đo cả một bộ số. Khi bộ số chỉ có một số thì hai cách là một. Chữ $\alpha$ là chữ a của Hy Lạp, đọc là an-pha. Ở trường, cái bóng ấy gọi là hình chiếu vuông góc. Hai nơi được viết là $\mathbf p$ và $\mathbf q$, còn $\mathbf r$ trong quy tắc cuối chính là cái quán.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuẩn | Thêm một con số, thêm một bình phương | Đo một chuyến đi, kể cả chuyến không vẽ được |
| Tích vô hướng bằng $0$ | Ánh sáng chiếu vuông góc với đường | Thử góc vuông bằng phép tính |
| Cái bóng | $3$ và $2$ trên con đường dài $5$ | Hiểu vì sao đường vòng không ngắn hơn |
| Bất đẳng thức Cauchy-Schwarz | Bóng không dài hơn sào | Biết trước tích vô hướng lớn nhất là bao nhiêu |
| Góc | Bốn cây sào và bốn cái bóng | So hướng của hai bộ số |
| Khoảng cách | Quán ăn trên ván trượt | Nói hai nơi cách nhau bao xa |

## Thử nghĩ xem

1. Chuyến đi $(1;2;2;4)$ dài bao nhiêu? Chuyến $(-2;3;6)$ có dài hơn không?
2. So hai vế của bất đẳng thức Cauchy-Schwarz cho $(1;2)$ và $(4;8)$, rồi cho $(1;2)$ và $(4;-2)$. Hai kết quả ấy nói gì về các chuyến đi?
3. Chủ quán nghe nói có một con đường dài $5$, và có một chỗ cách đầu này $2$, cách đầu kia cũng $2$. Ông có nên kéo quán tới đó không?

::: {.answers}
**Lời giải.** 1. $1+4+4+16=25$, nên độ dài là $5$. Chuyến kia dài hơn: $4+9+36=49$, độ dài là $7$. 2. Trước hết $4+16=20$, và $\sqrt5\cdot\sqrt{80}=\sqrt{400}=20$. Hai vế bằng nhau, vì chuyến thứ hai gấp $4$ lần chuyến thứ nhất. Sau đó $4-4=0$, còn vế phải là $\sqrt5\cdot\sqrt{20}=10$. Hai chuyến đi vuông góc với nhau. 3. Ông nên ở nhà. Theo bất đẳng thức tam giác, hai chặng cộng lại ít nhất là $5$, mà $2+2$ là $4$. Không có chỗ nào như thế.
:::

## Ghi chú lịch sử

**Sớm hơn Schwarz hai mươi lăm năm.** Ở Việt Nam, học sinh quen gọi bất đẳng thức này là bất đẳng thức Bunhiacopxki. Đó chính là Viktor Bunyakovsky, chỉ khác cách viết tên. Ở nhiều nước khác thì ngược lại: người ta nói "Cauchy-Schwarz", và tên ông bị bỏ quên. Augustin-Louis Cauchy chứng minh bất đẳng thức năm 1821 cho các bộ số, đúng như ta dùng ở đây. Bunyakovsky sinh năm 1804 ở Bar, nay thuộc Ukraina. Ông lấy bằng tiến sĩ ở Paris năm 1825, sau khi làm việc dưới sự hướng dẫn của Cauchy, rồi trở về Nga. Năm 1859 ông in bất đẳng thức cho tích phân, tức là cho diện tích dưới các đường cong. Hermann Amandus Schwarz in nó cho tích phân năm 1884 và không nhắc gì tới Bunyakovsky.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Viktor Yakovlevich Bunyakovsky", MacTutor History of Mathematics; "Cauchy Schwarz inequality" và "Bunyakovskii inequality", Encyclopedia of Mathematics.*

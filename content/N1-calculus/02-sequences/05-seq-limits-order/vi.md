---
title: Con thuyền kẹp giữa hai thuyền
form: 2
quote: "Trong sương mù tôi thổi cả những nốt sai. Nốt sai dễ tìm hơn."
by: "Cây trombone thứ nhất, trên đường về nhà"
---

Đêm ấy không ai nhìn thấy thuyền thư, nhưng ai cũng nghe được thuyền thư **không** ở đâu.

Thuyền không ở phía bên trái, vì bên trái là chiếc thuyền chở bốn mươi con ngỗng. Đàn ngỗng đang được đưa ra chợ và cả đàn phản đối. Thuyền không ở phía bên phải, vì bên phải là chiếc thuyền chở một trong hai ban kèn đồng đang trên đường về nhà. Cây trombone thứ nhất thổi không nghỉ để khỏi ai đâm phải mình. Giữa hai chiếc ấy là thuyền thư, không một ngọn đèn. Bà Palsev mặc áo dầu vàng đứng cầm lái, và bà lái bằng tai: không bao giờ sang bên trái đàn ngỗng, không bao giờ sang bên phải cây trombone.

Trên bờ, bà chủ quán cầm cái vung nồi với cái thìa. "Thuyền thư đang đi đâu thế?" bà gọi vào trong sương. "Bốn mươi con ngỗng," Oliver đáp, vì cậu vừa đếm xong các giọng. Hỏi một đằng, đáp một nẻo. Nhưng đàn ngỗng là một trong hai láng giềng của thuyền thư, mà có hai láng giềng là đủ.

![Hình 1. Ba con thuyền trong sương. Ta nhìn dọc theo sông, nên chỉ thấy chiếc nào bên trái, chiếc nào bên phải, chứ không thấy chiếc nào đi trước.](figs/01-vi.svg)

## Đôi tai biết gì

Ba con thuyền đi chiếc trước chiếc sau, mỗi chiếc cách bờ có quán một quãng riêng. Ta chỉ quan tâm đến quãng ấy, tính bằng mét. Bờ ở bên trái. Nốt sai cũng cho tai biết tiếng kèn từ đâu tới, nên phút nào Alice cũng ghi được chỗ của hai chiếc thuyền ngoài. Ở phút thứ $n$, đàn ngỗng ở chỗ $20-\frac6n$ còn cây trombone ở chỗ $20+\frac4n$.

| Phút thứ | 1 | 2 | 5 | 10 | 40 |
|---|---|---|---|---|---|
| Đàn ngỗng | 14 | 17 | 18,8 | 19,4 | 19,85 |
| Thuyền thư | ? | ? | ? | ? | ? |
| Trombone | 24 | 22 | 20,8 | 20,4 | 20,1 |
| Khoảng trống ở giữa | 10 | 5 | 2 | 1 | 0,25 |

Cả hai chiếc ngoài đều đi về 20. Phía cuối sông có một cây cầu cũ, chỉ có một khoang thông thuyền, cách bờ 20 mét, và thuyền nào cũng phải chui qua đó.

Hàng của thuyền thư bỏ trống. Thuyền muốn làm gì cũng được, miễn là vẫn ở giữa. Có điều, chỗ để muốn làm gì thì làm cứ hẹp dần. Ở phút thứ $n$ chỗ ấy chỉ còn $\frac{10}n$ mét.

## Ai ở bên trái thì vẫn ở bên trái

Trước hết ta xét một người láng giềng thôi. Đàn ngỗng lúc nào cũng ở bên trái thuyền thư. Giả sử thuyền thư đi về một chỗ nào đó. Chỗ của đàn ngỗng có thể nằm bên phải chỗ của thuyền thư không?

Ta thử bằng số. Cứ cho là đàn ngỗng đi về 21 còn thuyền thư đi về 20. Điểm chính giữa là 20,5. Từ một phút nào đó trở đi, đàn ngỗng cách 21 dưới nửa mét, nên con số của chúng lớn hơn 20,5. Từ một phút nào đó trở đi, thuyền thư cách 20 dưới nửa mét, nên con số của thuyền nhỏ hơn 20,5. Từ phút muộn hơn trong hai phút ấy, đàn ngỗng ở bên phải thuyền thư. Nhưng suốt đêm chúng vẫn ở bên trái kia mà. Vậy thuyền thư đi về 20 thì đàn ngỗng không thể đi về 21.

![Hình 2. Nếu đàn ngỗng đi về 21 và thuyền thư đi về 20 thì từ một phút nào đó, đàn ngỗng nằm sai bên.](figs/02-vi.svg)

Với hai chỗ bất kỳ nằm ngược thứ tự, ta vẫn làm y như thế với điểm chính giữa. Vậy **giới hạn giữ nguyên thứ tự**: nếu $a_n\le b_n$ với mọi $n$ và cả hai dãy có giới hạn thì $\lim a_n\le\lim b_n$.

## Nét gạch nhỏ dưới dấu bé hơn

Sao quy tắc lại viết $\le$, "không lớn hơn", mà không viết $<$? Cứ nhìn đàn ngỗng thì rõ. Phút nào chúng cũng ở bên trái khoang thông thuyền: 14, 17, 18, 18,5... Số nào cũng nhỏ hơn 20, không số nào bằng 20. Thế mà giới hạn lại là 20. Một khoảng cách chưa bao giờ bằng 0 vẫn có thể dần tới 0.

![Hình 3. Mọi vị trí của đàn ngỗng đều nhỏ hơn 20. Giới hạn thì nằm ngay trên vạch.](figs/03-vi.svg)

Vì thế khi qua giới hạn, dấu $<$ trở thành $\le$. Ai viết "số hạng nào cũng nhỏ hơn 20, nên giới hạn nhỏ hơn 20" là đã hứa quá lời. Câu "không lớn hơn 20" mới đúng.

## Giữa đàn ngỗng và cây trombone

Bây giờ ta lấy cả hai láng giềng, và để bà chủ quán chơi trò cược. Bà nêu nửa mét. Từ phút 13 trở đi, đàn ngỗng ở chỗ lớn hơn 19,5, vì lúc ấy $\frac6n$ nhỏ hơn $\frac12$. Từ phút 9 trở đi, cây trombone ở chỗ nhỏ hơn 20,5. Vậy kể từ phút 13, cả hai nằm trong dải từ 19,5 đến 20,5. Còn thuyền thư? Láng giềng bên trái đã lớn hơn 19,5, láng giềng bên phải lại nhỏ hơn 20,5. Thuyền thư hết đường chọn lựa và cũng phải nằm trong dải.

![Hình 4. Từ phút 13 trở đi, cả hai thuyền ngoài nằm trong dải nửa mét, và mọi thứ ở giữa cũng thế. Ở phút 1 và phút 2, đàn ngỗng còn nằm dưới mép hình.](figs/04-vi.svg)

Bà chủ quán nêu một xentimét thì phải chờ lâu hơn, rồi mọi việc lại diễn ra y như vậy. Với mỗi $\varepsilon$, hai chiếc thuyền ngoài nói ra một phút, và thuyền thư giữ hộ lời hứa ấy mà chẳng hề hay biết. Vậy thuyền thư đi về 20.

Đó là **định lý kẹp**. Có một điều dễ bị bỏ qua. Trong truyện dây phơi, ta phải biết trước rằng phần nào cũng có giới hạn. Ở đây chẳng ai hứa rằng thuyền thư có giới hạn. Hai láng giềng chứng minh cả hai điều một lúc: thuyền có giới hạn, và giới hạn ấy là số nào.

::: {.verse}
**Bài hát trong sương**

| Sương dày đèn tắt tối om,
| Bên này ngỗng quát om sòm suốt đêm.
| Bên kia kèn thổi chẳng êm,
| Nửa bài hành khúc lại thêm nửa bài.
|
| Thuyền thư đi giữa sông dài,
| Ngỗng kêu bên nọ, kèn sai bên này.
| Ngỗng, kèn một chỗ sum vầy,
| Thuyền thư cũng đến nơi đây, ướt mèm.
:::

Khi sương tan, bà Palsev đưa nhật ký ra. Ở phút thứ $n$, thuyền thư đã ở chỗ

$$b_n=20+\frac{3\sin n}{n}.$$

Sin của $n$, viết $\sin n$, là độ cao của một điểm đã đi được quãng $n$ dọc theo đường tròn bán kính 1. Vì thế số ấy luôn ở giữa $-1$ và 1. Nó cứ lên rồi lại xuống và không có giới hạn. (Điều này đúng, nhưng ở đây ta không chứng minh.) Vì thế quy tắc nhân không nói được $\sin n\cdot\frac1n$ sẽ ra sao. Hai láng giềng thì nói được. Số $\frac{3\sin n}n$ nằm giữa $-\frac3n$ và $\frac3n$, mà cả hai số này đều dần tới 0.

![Hình 5. Nhật ký của thuyền thư, mỗi phút một điểm. Nét nối chỉ để dễ nhìn, không cho biết thuyền ở đâu giữa hai phút.](figs/05-vi.svg)

## Một luồng bỏ trống

Oliver thích định lý này đến mức muốn dùng ngay. Cạnh quán có hai chiếc thuyền thả neo, một chiếc ở mét 14, một chiếc ở mét 26. "Ở giữa chắc chắn phải yên," cậu nói, "vì cả hai láng giềng đều yên."

Ở giữa là một chiếc thuyền con chở hai anh em họ chẳng bao giờ đồng ý với nhau. Thuyền ở mét 15, rồi mét 25, rồi lại về mét 15. Cả hai láng giềng đều có giới hạn, nhưng không phải **cùng một** giới hạn. Giữa họ có 12 mét, và trong 12 mét thì cãi nhau đến bao giờ cũng được.

![Hình 6. Hai thuyền ngoài nằm yên ở 14 và ở 26. Chiếc thuyền ở giữa có thể nhảy từ 15 sang 25 rồi trở lại, không bao giờ dừng.](figs/06-vi.svg)

Cũng chẳng cần đến 12 mét. Chỉ cần một gang tay còn trống mãi, con thuyền vẫn có thể nhảy qua nhảy lại trong gang tay ấy. Phải đến khi khoảng trống dần tới 0 thì mới không còn gì để chọn.

## Tối nay sai bao nhiêu?

Giới hạn nói về chuyện sau cùng, còn bà chủ quán thì muốn bắc nồi súp lên bếp ngay bây giờ. Lúc ấy là phút 40. Thuyền thư đang ở đâu?

Hai láng giềng trả lời được cả câu này. Thuyền ở giữa 19,85 và 20,1. Chính xác chỗ nào thì không ai biết, nhưng nếu ta nói "ở 20" thì cùng lắm sai 0,15 mét, và như thế đủ tốt cho một nồi súp.

![Hình 7. Phút 40. Thuyền thư ở đâu đó trên đoạn giữa hai láng giềng, và đoạn này dài 25 xentimét.](figs/07-vi.svg)

Như vậy hai láng giềng cho ta nhiều hơn một giới hạn. Họ cho một **cận của sai số** ở từng phút một, tức là một con số mà sai số không thể vượt quá. Ai biết giới hạn là 20 thì lấy khoảng cách từ 20 đến láng giềng ở xa hơn, ở đây là $20-19{,}85=0{,}15$. Ai chưa biết giới hạn thì cứ nói một chỗ bất kỳ giữa hai láng giềng. Khi đó sai số không quá cả khoảng trống giữa họ, ở đây là 0,25. Nhờ vậy ta tính được cả một con số chưa biết, và đến bước nào cũng biết mình tính tốt đến đâu.

## Láng giềng của một công thức

Trong phép tính, ta phải tự đi tìm láng giềng. Hãy lấy

$$b_n=\frac{n}{n^2+1}.$$

Số này lớn hơn 0. Để có láng giềng bên kia, ta làm cho mẫu số nhỏ đi, khi đó phân số lớn lên: $\frac n{n^2+1}<\frac n{n^2}=\frac1n$. Vậy $b_n$ nằm giữa 0 và $\frac1n$. Láng giềng bên trái đứng yên ở 0, láng giềng bên phải dần tới 0. Vậy $b_n$ dần tới 0.

| $n$ | 1 | 2 | 3 | 10 |
|---|---|---|---|---|
| láng giềng trái | 0 | 0 | 0 | 0 |
| $\frac n{n^2+1}$ | 0,5 | 0,4 | 0,3 | khoảng 0,099 |
| láng giềng phải $\frac1n$ | 1 | 0,5 | khoảng 0,333 | 0,1 |

Mẹo ở đây là bỏ bớt những gì vướng víu, như số $+1$ này. Láng giềng chỉ cần là một ước lượng thô. Nhưng láng giềng phải ở đúng bên, và ta phải biết láng giềng ấy đi về đâu.

## Con đường đã đi

![Hình 8. Từ hai láng giềng ồn ào đến một giới hạn chưa ai trông thấy.](figs/08-vi.svg)

Qua giới hạn thứ tự vẫn còn, nhưng $<$ trở thành $\le$. Nếu hai láng giềng cùng đi về một chỗ thì mọi thứ ở giữa cũng đi về đó, kể cả khi trước đấy chẳng ai biết ở giữa có giới hạn hay không. Và vào lúc nào cũng vậy, khoảng trống giữa hai láng giềng cho biết ta sai nhiều nhất là bao nhiêu.

Bà Palsev bước vào bếp, tay cắp một con ngỗng không của ai cả. Định lý thì tốt, bà bảo, nhưng phải quen biết láng giềng đã. Trong sương bà không tin người lạ. Bà chỉ lái theo những con thuyền mà bà biết rõ sẽ đi về đâu, và bà có ghi thành danh sách. Rồi bà rút trong áo dầu ra một cuốn sổ rất nhỏ và rất ướt. Trong sổ có những ai?

## Bí mật toán học

> **Thứ tự.** Nếu $a_n\to a$, $b_n\to b$ và $a_n\le b_n$ với mọi $n$ kể từ một chỉ số nào đó thì $a\le b$. Từ $a_n<b_n$ cũng chỉ suy ra được $a\le b$.
>
> **Định lý kẹp.** Nếu
>
> $$a_n\le b_n\le c_n\quad\text{với mọi }n\text{ kể từ một chỉ số nào đó},$$
>
> và $a_n\to L$, $c_n\to L$ thì $b_n\to L$.
>
> **Với cận của sai số.** Nếu $|b_n-L|\le d_n$ kể từ một chỉ số nào đó và $d_n\to0$ thì $b_n\to L$.

Cách đọc ký hiệu: $a_n\le b_n\le c_n$ là hai câu viết gộp, $a_n\le b_n$ và $b_n\le c_n$. Ba chữ ấy là đàn ngỗng, thuyền thư và cây trombone. Được phép nói "kể từ một chỉ số nào đó", vì giới hạn chỉ phụ thuộc vào cái đuôi của dãy. Số $d_n$ là cận cho sai số của số hạng thứ $n$.

**Chứng minh phần thứ tự.** Giả sử $a>b$ và đặt $\varepsilon=\frac{a-b}2$. Khi đó $a-\varepsilon$ và $b+\varepsilon$ là cùng một số, tức là điểm chính giữa. Với mọi $n$ đủ lớn ta có $a_n>a-\varepsilon=b+\varepsilon>b_n$. Điều này trái với $a_n\le b_n$.

**Chứng minh định lý kẹp.** Cho $\varepsilon>0$. Từ một chỉ số nào đó $L-\varepsilon<a_n$, từ một chỉ số nào đó $c_n<L+\varepsilon$, và từ một chỉ số nào đó ta có đúng thứ tự. Kể từ số lớn nhất trong ba chỉ số ấy,

$$L-\varepsilon<a_n\le b_n\le c_n<L+\varepsilon,$$

nên $|b_n-L|<\varepsilon$. Câu cuối cùng trong khung là định lý kẹp với hai láng giềng $L-d_n$ và $L+d_n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn giữ thứ tự | Đàn ngỗng vẫn ở bên trái | So sánh những giới hạn không tính được |
| $<$ trở thành $\le$ | Đàn ngỗng nhỏ hơn 20, giới hạn bằng 20 | Khỏi hứa quá lời |
| Định lý kẹp | Ngỗng, thuyền thư, trombone | Có được giới hạn, và biết là có giới hạn |
| Hai bên cùng một giới hạn | Luồng bỏ trống 12 mét | Biết khi nào định lý không nói gì |
| Cận của sai số | 15 xentimét ở phút 40 | Nói được hôm nay có thể sai bao nhiêu |
| Láng giềng ước lượng thô | $\frac n{n^2+1}<\frac1n$ | Bỏ bớt những gì vướng víu |

## Thử nghĩ xem

1. Cosin cũng như sin, luôn ở giữa $-1$ và 1. Dãy $\frac{\cos(n^2)}n$ đi về đâu? Từ số $n$ nào trở đi thì chắc chắn dãy cách giới hạn dưới 0,01?
2. Mọi số hạng của một dãy đều nhỏ hơn 5, và dãy có giới hạn. Giới hạn có thể bằng 5 không? Có thể bằng 5,001 không?
3. Láng giềng bên trái là $3-\frac1n$, láng giềng bên phải là $3{,}1+\frac1n$. Về một dãy nằm ở giữa, ta biết chắc điều gì?

::: {.answers}
**Lời giải.** 1. Số hạng nằm giữa $-\frac1n$ và $\frac1n$, và dãy dần tới 0. Với $n\ge101$, cận $\frac1n$ nhỏ hơn 0,01. 2. Có thể bằng 5, chẳng hạn $5-\frac1n$. Không thể bằng 5,001, vì giới hạn không lớn hơn 5. 3. Dãy ấy chưa chắc có giới hạn, vì vẫn còn trống 0,1. Nhưng nếu có thì giới hạn không nhỏ hơn 3 và không lớn hơn 3,1. Đó là quy tắc thứ tự, dùng hai lần.
:::

## Ghi chú lịch sử

**Vòng tròn giữa hai hàng rào.** Archimedes muốn biết chu vi hình tròn gấp mấy lần đường kính. Ông vẽ một đa giác ở trong và một đa giác ở ngoài đường tròn, lúc đầu 6 cạnh, rồi 12, 24, 48 và cuối cùng là 96 cạnh. Đường tròn dài hơn hàng rào trong và ngắn hơn hàng rào ngoài. Nhờ vậy ông tìm ra rằng số cần tìm nhỏ hơn $3\frac17$ và lớn hơn $3\frac{10}{71}$. Hai số này chỉ cách nhau khoảng 0,002. Ngày nay số ấy có tên là $\pi$, và người ta vẫn cho biết nó theo cách ấy, bằng hai láng giềng, vì không ai viết ra được hết các chữ số của nó.

*Nguồn: Archimedes, "Measurement of a Circle", mệnh đề 3, theo lời kể của T. L. Heath, "Archimedes", 1920, Project Gutenberg.*

**Định lý có cảnh sát.** Ở trường học Pháp, định lý kẹp có tên là "théorème des gendarmes", định lý những người cảnh sát. Hai viên cảnh sát đi hai bên, ở giữa là một tù nhân. Nếu cả hai viên cảnh sát về đồn thì tù nhân cũng về đồn, dù hôm ấy ông ta định đi đâu. Một bộ bách khoa toàn thư của Ý ghi định lý này dưới tên "teorema del confronto", định lý so sánh. Hai viên cảnh sát còn cho thấy cả điều kiện của định lý. Nếu hai người về hai đồn khác nhau thì ta chẳng biết được bao nhiêu về người tù, như Oliver với hai chiếc thuyền thả neo.

*Nguồn: "Théorème des gendarmes", từ điển Bibm@th.net; "Confronto, teorema del", Enciclopedia della Matematica, Treccani, 2013.*

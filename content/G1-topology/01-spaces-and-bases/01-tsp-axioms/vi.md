---
title: Cửa hàng không bán thước
form: 2
quote: "Thước kẻ à? Có ngay. Thế cháu muốn một mét dài chừng nào?"
by: "Bà chủ tiệm cạnh nhà ga"
---

Cửa hàng bên cạnh nhà ga bán bốn mươi loại dây, nhưng không có lấy một cây thước. Alice và Oliver đến Topolia nghỉ hè, và đoàn tàu chở hai bạn vừa chạy đi mất. Giáo sư Abel viết thư bảo rằng ông đã thuê một ngôi nhà ở khu Vườn. Oliver muốn biết từ đây đến đó bao xa, nên cậu cần một tấm bản đồ và một cây thước.

Bản đồ thì có. Bà chủ tiệm trải nó lên quầy, rồi trong lúc tìm túi giấy bà chống khuỷu tay lên. Khu Vườn trôi xa khu Cảng thêm một gang tay. Tấm bản đồ được in trên cao su.

Oliver đợi cho bản đồ phẳng lại rồi hỏi mua thước lần nữa. Bà chủ nắm hai góc bản đồ, hỏi: "Cháu muốn đo độ dài nào, cái này, hay là cái này?" Giữa hai câu hỏi, bà đã kéo một cái. Bà bảo tục lệ xứ này là thế. Ở đây, vật gì cũng được uốn, được kéo thoải mái, miễn là đừng làm rách. Có cây thước vào thì chỉ thêm cãi nhau. Nhưng nếu không ai được hỏi bao xa, thì một tấm bản đồ còn nói được điều gì?

## Kéo cao su, cái gì không đổi?

Trên bản đồ có bốn ngôi nhà A, B, C và D. Nhà giáo sư thuê là nhà A. Một đường nét đứt bao quanh A và B, bên cạnh ghi chữ "Vườn". Một đường nữa bao quanh C và D, ghi chữ "Cảng". Oliver lấy ngón tay cái làm thước, hỏi tấm bản đồ mấy câu. Sau đó bà chủ kéo bản đồ ra, và cậu hỏi lại đúng những câu ấy.

| Câu hỏi | Bản đồ để yên | Bản đồ bị kéo |
|---|---|---|
| Từ A đến B bao xa? | 2 ngón tay | 5 ngón tay |
| Từ B đến C bao xa? | 3 ngón tay | 3 ngón tay |
| Nhà nào gần B hơn? | A | C |
| A và B có chung một khu phố không? | có | có |
| C có ở khu Vườn không? | không | không |

![Hình 1. Bản đồ để yên và bản đồ bị kéo. Các độ dài thay đổi. Đường nét đứt đi theo những ngôi nhà nằm bên trong.](figs/01-vi.svg)

Đến cả chữ "gần hơn" cũng tùy vào bàn tay đang kéo. Hai câu trả lời cuối thì không, vì đường nét đứt in trên cùng một tấm cao su với các ngôi nhà, nhà đi đâu đường theo đó. Vì vậy, ở mặt sau bản đồ, bà chủ chỉ in những gì lúc nào cũng đúng. Đó là danh sách tất cả các khu phố, và danh sách ấy rất ngắn:

$$\varnothing,\qquad\{A,B\},\qquad\{C,D\},\qquad\{A,B,C,D\}.$$

Dấu ngoặc nhọn ghi các ngôi nhà của một khu phố. Ký hiệu $\varnothing$ là khu phố rỗng, không có ai ở. Bà chủ quý khu này lắm, vì chưa bao giờ có ai ở đó than phiền điều gì.

Ở Topolia, danh sách như thế *chính là* thị trấn. Tập hợp tất cả các ngôi nhà gọi là $X$. Danh sách gọi là một **tô pô** trên $X$, viết là $\mathcal T$, còn $X$ cùng với danh sách ấy là một **không gian tô pô**. Mỗi khu phố trong danh sách gọi là một **tập mở**. Về một nơi chốn, ta chỉ được biết có chừng ấy. Từ chừng ấy mà tìm ra được bao nhiêu điều, cả cuốn sách này sẽ kể.

## Mỗi người một khoảng quanh mình

Không phải danh sách nào cũng dùng được. Có ba điều luật. Muốn biết luật từ đâu ra, ta hãy tạm rời bốn ngôi nhà để bước ra con đường trước cửa tiệm. Con đường ấy thẳng tắp, không có điểm cuối, và ở mỗi số đều có một người: ở số $1$, ở số $2$, ở số một phần hai, ở số $0{,}99$. Nhìn số là biết ai ở giữa ai, thế là đủ.

Hãy lấy một khu phố gồm mọi số nằm giữa $0$ và $1$, không kể chính $0$ và $1$. Người ở số $0{,}9$ còn một khoảng quanh mình trong khu ấy. Mọi người từ $0{,}8$ đến $0{,}95$ cũng thuộc khu phố, nên ông ta bước một bước nhỏ sang trái hay sang phải thì vẫn chưa ra khỏi khu. Người ở số $0{,}99$ có khoảng hẹp hơn, nhưng vẫn có, chẳng hạn từ $0{,}98$ đến $0{,}995$. Oliver đi tìm ngôi nhà cuối cùng, ngôi nhà sát tường. Không có ngôi nhà nào như vậy, vì giữa mỗi số và số $1$ luôn còn một số nữa.

Bây giờ cho người ở số $1$ vào khu phố. Người này chỉ cần bước sang phải một bước, nhỏ đến mấy, là đã ra ngoài. Ở phía ấy ông ta không có khoảng nào, và thêm ông ta vào thì khu phố không còn mở nữa.

![Hình 2. Ở trên: ai ở giữa 0 và 1 cũng còn một khoảng ở cả hai phía. Ở dưới: người ở số 1 không có khoảng nào bên phải. Trong mọi hình, mép nét đứt không thuộc tập hợp, mép nét liền thì thuộc.](figs/02-vi.svg)

Vậy trên con đường này, chữ "mở" chẳng dính dáng gì đến cửa ngõ. Mở nghĩa là: **mỗi cư dân còn một khoảng quanh mình ở mọi phía, và cả khoảng ấy vẫn thuộc khu phố.** Khoảng ấy rộng hay hẹp không quan trọng.

Có thể làm gì với những khu phố như vậy? Cả con đường là một khu phố. Khu rỗng cũng là một khu phố, vì không có ai ở thì lấy ai mà kêu chật. Gộp các khu lại với nhau, hai khu, một nghìn khu hay vô số khu, thì mỗi người vẫn giữ nguyên khoảng đã có trong khu cũ của mình. Còn khi hai khu chồng lên nhau, hãy nhìn một người thuộc cả hai. Khu thứ nhất cho người ấy một khoảng, khu thứ hai cho một khoảng khác. Trong hai đầu bên trái, người ấy chọn đầu gần mình hơn, và bên phải cũng chọn như thế. Khoảng nhỏ này nằm trong cả hai khu, nên phần chung lại mở.

Oliver muốn cho nhiều hơn hai khu chồng lên nhau. Ở số $0$ có một cột đèn mang rất nhiều bóng. Bóng thứ nhất chiếu sáng con đường từ $-1$ đến $1$, bóng thứ hai từ $-\frac12$ đến $\frac12$, bóng thứ ba từ $-\frac13$ đến $\frac13$, cứ thế ngắn dần, và lần nào cũng không kể hai đầu. Mỗi đoạn sáng là một khu phố. Chỗ nào được mọi bóng đèn cùng chiếu tới? Số $0$ thì có. Số $0{,}01$ thì không, vì bóng thứ $100$ không chiếu tới đó, và mọi chỗ khác cũng nằm trong bóng tối của một bóng đèn nào đấy. Chỉ còn lại đúng cái cột, mà cái cột đứng một mình thì chẳng có khoảng nào quanh nó. Trong hai khoảng, hay bảy khoảng, ta chọn được khoảng nhỏ nhất. Trong vô số khoảng, có khi tìm mãi không ra khoảng nhỏ nhất.

![Hình 3. Bên trái: người thuộc cả hai khu chọn đầu gần mình hơn ở mỗi phía. Bên phải: các bóng đèn chiếu những đoạn ngắn dần, và chỉ có cột đèn được mọi bóng cùng chiếu tới.](figs/03-vi.svg)

Và đây là ba điều luật của xứ sở này:

1. Cả thị trấn $X$ và khu phố rỗng $\varnothing$ đều có trong danh sách.
2. Gộp các khu phố trong danh sách lại, bao nhiêu khu cũng được, thì kết quả cũng có trong danh sách. Kết quả ấy gọi là **hợp** của chúng.
3. Nếu hai khu phố trong danh sách chồng lên nhau thì phần chung cũng có trong danh sách. Phần ấy gọi là **giao** của chúng.

Với ba khu phố, ta dùng luật thứ ba hai lần, và cứ thế cho mọi số hữu hạn. Có ba điều luật rồi, Topolia chẳng cần gì thêm ở con đường ấy nữa, không cần các con số, cũng không cần bên trái hay bên phải. Danh sách nào tuân theo ba luật đều là một tô pô, bất kể từ đâu mà có.

::: {.verse}
**Lời bà chủ tiệm**

| Tiệm tôi bán kéo, bán diều,
| Có chuông, có chổi, có nhiều thứ dây.
| Thước thì chẳng bán ở đây,
| Kéo căng tấm bản đồ này mà xem:
| Dẫu cho phố giãn dài thêm,
| Người chung khu phố ngày đêm chẳng rời.
:::

## Oliver lập một thị trấn

Danh sách thì Oliver cũng viết được. Trên mặt sau tấm vé tàu, cậu lập một thị trấn, vẫn với bốn ngôi nhà ấy. Nhà A phải là một khu phố, vì hai bạn sắp ở đó. Nhà B cũng vậy, cho hàng xóm khỏi buồn. Rồi cậu ghi thêm cả thị trấn và khu rỗng, đúng như luật thứ nhất.

Bà chủ lấy ngón tay dò từng dòng. A là một khu phố, B là một khu phố, vậy theo luật thứ hai $\{A,B\}$ cũng phải là một khu phố, mà trong danh sách không có. Oliver gạch hai ngôi nhà riêng lẻ, viết vào $\{A,B\}$ và $\{B,C\}$. Ngón tay lại dừng. Hai khu này có chung nhà B, nên luật thứ ba đòi $\{B\}$. Gộp lại, chúng thành $\{A,B,C\}$, và luật thứ hai đòi khu ấy. Thêm hai khu này vào, tấm vé cuối cùng cũng thành một thị trấn:

$$\varnothing,\quad\{B\},\quad\{A,B\},\quad\{B,C\},\quad\{A,B,C\},\quad\{A,B,C,D\}.$$

![Hình 4. Hai danh sách của Oliver. Các đường nét đứt màu cam là những khu phố mà luật đòi hỏi, còn danh sách thì thiếu.](figs/04-vi.svg)

Không phải chỉ mình Oliver viết sai. Với hai ngôi nhà thì có bốn tập hợp nhà, mỗi tập hoặc có hoặc không có trong danh sách, vậy có $2\cdot2\cdot2\cdot2=16$ danh sách. Ta thử từng cái được, còn khi nhiều nhà hơn thì nhờ máy.

| Có mấy nhà | Tất cả danh sách | Danh sách tuân theo ba luật |
|---:|---:|---:|
| 1 | 4 | 1 |
| 2 | 16 | 4 |
| 3 | 256 | 29 |
| 4 | 65 536 | 355 |

Vậy chỉ với bốn ngôi nhà đã có $355$ danh sách. Ở đây nhà nào giữ tên nhà nấy: danh sách chỉ cho riêng nhà A một khu và danh sách y như thế nhưng thay A bằng B được tính là hai. Nhà thì vẫn là những ngôi nhà ấy, chỉ có danh sách là khác nhau. Danh sách ngắn nhất và danh sách dài nhất có tên riêng. Nếu danh sách chỉ gồm $\varnothing$ và $X$ thì đó là **tô pô tầm thường** (có sách gọi là tô pô thô). Không khu phố nào phân biệt được nhà này với nhà kia. Nếu tập hợp nhà nào cũng có trong danh sách thì đó là **tô pô rời rạc**, và mỗi nhà là một khu phố riêng.

![Hình 5. Ba thị trấn với cùng bốn ngôi nhà. Bên trái, khu phố duy nhất có người ở là cả thị trấn. Bên phải, mỗi nhà là một khu phố.](figs/05-vi.svg)

## Ngôi nhà có người thổi kèn

Trong bốn thị trấn hai nhà, có hai thị trấn là danh sách ngắn nhất và danh sách dài nhất ấy. Hai thị trấn còn lại thật ra là một, chỉ đổi tên hai nhà cho nhau, và đó là một thị trấn lạ. Hãy gọi hai nhà là $0$ và $1$. Các khu phố là $\varnothing$, $\{1\}$ và $\{0,1\}$. Trong nhà $1$ có một ông thổi kèn. Ông có một khu phố cho riêng mình. Khi nói khu phố *quanh* một ngôi nhà, ta muốn nói khu phố có ngôi nhà ấy ở trong. Nhà không cần nằm chính giữa. Khu phố duy nhất quanh nhà $0$ là cả thị trấn, nên người ở nhà ấy, dù chọn khu nào, cũng có ông thổi kèn trong khu của mình. Nhà $0$ không có khu phố nào vắng ông thổi kèn, còn ông thì có một khu phố vắng nhà $0$.

Thị trấn này gọi là **không gian Sierpiński**. Có cây thước nào cho ra danh sách như vậy không? Cây thước làm ra khu phố y như trên con đường: một tập là khu phố nếu mỗi nhà trong tập có một khoảng quanh mình, nghĩa là có một độ dài sao cho mọi nhà cách nhà ấy chưa đến chừng đó cũng thuộc tập. Giả sử có người đo được khoảng cách $r$ từ nhà $0$ đến nhà $1$, và $r$ lớn hơn $0$. Những nhà nào cách nhà $0$ chưa đến nửa $r$? Chỉ có chính nhà $0$. Vậy $\{0\}$ đã đủ khoảng để là một khu phố, mà danh sách không có khu ấy.

Với thị trấn hữu hạn nào cũng lập luận được như thế. Lấy khoảng cách nhỏ nhất giữa hai nhà rồi chia đôi. Khi đó quanh mỗi nhà có một khoảng không có nhà nào khác, vậy mỗi nhà là một khu phố, và theo luật thứ hai thì tập hợp nhà nào cũng là khu phố. Với một thị trấn hữu hạn, cây thước chỉ cho ra được tô pô rời rạc. Trong $355$ thị trấn bốn nhà, có $354$ thị trấn không cây thước nào khớp.

![Hình 6. Thị trấn có người thổi kèn. Bên trái là hai khu phố có người ở. Bên phải là khoảng mà cây thước sẽ cho nhà 0.](figs/06-vi.svg)

Có thể bạn nghĩ rằng tại những thị trấn ấy nhỏ quá. Bà chủ tiệm bèn kể về một con phố có các nhà $1,2,3,\dots$, đánh số mãi không hết. Ở đó, một khu phố hoặc là khu rỗng, hoặc chỉ bỏ ra ngoài một số hữu hạn ngôi nhà. Ba luật đều đúng. Nếu một khu bỏ nhà $3$ và nhà $5$, khu kia bỏ nhà $1$, thì phần chung bỏ các nhà $1$, $3$ và $5$, vẫn là hữu hạn, còn hợp của chúng không bỏ nhà nào. Đây là **tô pô đối hữu hạn**, nghĩa là phần bị bỏ ra thì hữu hạn.

Trong tô pô này, hai khu phố bất kỳ có người ở bao giờ cũng có vô số nhà chung, vì cả hai cộng lại chỉ bỏ hữu hạn nhà. Có thước thì lại khác. Hai nhà cách nhau $r$ sẽ có hai khoảng không chung ai: những nhà cách nhà thứ nhất chưa đến nửa $r$, và những nhà cách nhà thứ hai chưa đến nửa $r$. Nếu có người ở trong cả hai khoảng thì đi vòng qua nhà người ấy còn ngắn hơn $r$, mà không đường nào ngắn hơn khoảng cách được. Vậy con phố này cũng không cây thước nào khớp, tuy nhà thì nhiều vô kể.

![Hình 7. Con phố không có điểm cuối. Khu phố thứ nhất bỏ nhà 3 và nhà 5, khu phố thứ hai bỏ nhà 1. Mọi nhà còn lại đều thuộc cả hai khu.](figs/07-vi.svg)

## Vì sao chẳng ai mua thước

Oliver tính xem mình đã mất những gì. Trong cửa hàng này, cậu không hỏi được dài bao nhiêu, rộng bao nhiêu, xa bao nhiêu. Bánh mì mua ở lò về đến nhà thì nguội, mà không danh sách khu phố nào cho biết nguội sau bao nhiêu bước.

Nhưng điều gì chỉ nói bằng khu phố thì ai kéo bản đồ cũng vẫn đúng. Bản đồ tàu điện ngầm được vẽ theo kiểu ấy. Độ dài trên bản đồ sai hết, vậy mà ai cũng xuống đúng ga, vì bản đồ cho thấy những ga nào nằm trên cùng một tuyến, và ga nào ở giữa những ga nào. Còn một điều nữa. Điều gì chứng minh được chỉ từ ba luật thì đúng cho mọi thị trấn cùng một lúc, trên con đường trước cửa tiệm, ở con phố không có điểm cuối, và cả bên cạnh ông thổi kèn. Mà thị trấn thì nhiều hơn hẳn những gì cây thước tạo ra được.

Thế là hai bạn đổi câu hỏi: làm sao biết là đã đến nơi? "Khi nào các cháu ngửi thấy mùi hoa hồng," bà chủ đáp, "mà bước thêm một bước về phía nào cũng vẫn thấy mùi hoa hồng." Đó là một khu phố quanh nhà A, và chẳng ai phải đo đạc gì. Hai bạn mua tấm bản đồ và sáu sải dây, đo bằng tay bà chủ tiệm.

## Con đường đã đi

![Hình 8. Từ tấm bản đồ cao su đến những thị trấn không có thước nào khớp.](figs/08-vi.svg)

Trên chiếc túi giấy có in ba điều luật, theo lời bà chủ tiệm.

::: {.verse}
**In trên túi giấy**

| Mọi nhà, và chẳng nhà nào,
| Hai khu ấy phải ghi vào đầu trang.
| Gộp bao nhiêu cũng vào hàng,
| Phần chung hai mảnh cũng mang vào ghi.
| Nhưng giao vô tận mà chi?
| Cột đèn trơ trọi, còn gì chung quanh!
:::

Đi qua ngôi nhà cuối cùng trên phố Nhà Ga thì bắt đầu có mùi hoa hồng. Trước mặt là một bức tường có cánh cổng, trên cổng treo một tấm biển. Một người đã viết lên đó chữ MỞ, một người khác viết chữ ĐÓNG, và cả hai chữ đều còn ướt sơn. Chữ nào đúng?

## Bí mật toán học

> **Tô pô:** một tô pô trên tập $X$ là một họ $\mathcal T$ gồm các tập con của $X$, thỏa ba điều luật. (1) $\varnothing\in\mathcal T$ và $X\in\mathcal T$. (2) Hợp của các phần tử bất kỳ của $\mathcal T$ thuộc $\mathcal T$. (3) Nếu $U,V\in\mathcal T$ thì $U\cap V\in\mathcal T$.
>
> **Tập mở:** một phần tử của $\mathcal T$. Cặp $(X,\mathcal T)$ là một **không gian tô pô**.
>
> **Trên đường thẳng:** $U\subseteq\mathbb R$ là tập mở nếu với mỗi $x\in U$ có hai số $a<x<b$ sao cho mọi số nằm giữa $a$ và $b$ đều thuộc $U$.
>
> **Ví dụ:** $\{\varnothing,X\}$ là tô pô tầm thường, họ mọi tập con là tô pô rời rạc. Trong tô pô đối hữu hạn, $U$ mở nếu $U=\varnothing$ hoặc phần của $X$ nằm ngoài $U$ là hữu hạn.
>
> **Từ một cây thước:** tô pô sinh ra từ một khoảng cách gọi là **khả metric**. Trên một tập hữu hạn, chỉ tô pô rời rạc là khả metric.

Ký hiệu $\in$ nghĩa là thuộc một tập hợp, còn $\subseteq$ nghĩa là mọi phần tử của tập thứ nhất đều thuộc tập thứ hai. Hợp viết là $U\cup V$, giao viết là $U\cap V$. Tập con là tập hợp gồm một số điểm của $X$, có thể lấy tất cả, có thể không lấy điểm nào. Chữ $\mathbb R$ chỉ tất cả các số trên đường thẳng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tô pô là một danh sách | Mặt sau tấm bản đồ cao su | Mô tả một nơi mà không cần độ dài |
| Mở | Mỗi người một khoảng quanh mình | Biết tập nào được ghi vào danh sách |
| Chỉ giao hữu hạn khu | Nhiều bóng đèn trên một cột | Nhớ vì sao luật 3 chỉ nói đến hữu hạn |
| Rời rạc và tầm thường | Mỗi nhà một khu, hoặc tất cả một khu | Danh sách lớn nhất và nhỏ nhất |
| Không gian Sierpiński | Ngôi nhà lúc nào cũng nghe tiếng kèn | Một nơi không cây thước nào tạo ra được |
| Tô pô đối hữu hạn | Con phố mà khu nào cũng chồng lên nhau | Một nơi vô hạn không cây thước nào tạo ra được |

## Thử nghĩ xem

1. Một thị trấn có các nhà A, B và C, và trong danh sách có $\{A,B\}$ và $\{A,C\}$. Danh sách còn phải có những gì? Thêm vào rồi thì đã xong chưa?
2. Trên con đường trước cửa tiệm, lấy mọi số trừ các số nguyên. Tập này có mở không? Tập các số nguyên có mở không?
3. Trên con phố không có điểm cuối, với mỗi số chẵn hãy lấy khu phố chỉ bỏ đúng ngôi nhà ấy. Phần chung của tất cả các khu này là gì, và có phải là một khu phố không?

::: {.answers}
**Lời giải.** 1. $\{A\}$ theo luật thứ ba, $\{A,B,C\}$ theo luật thứ hai và cả luật thứ nhất, $\varnothing$ theo luật thứ nhất. Khi đó cả ba luật đều đúng với năm khu phố. 2. Tập thứ nhất mở. Một số không nguyên nằm giữa hai số nguyên liền nhau, và mọi người ở giữa hai số ấy đều thuộc tập này. Tập các số nguyên không mở: sát số $3$, cả hai phía, đều có những số không nguyên. 3. Phần chung là các nhà số lẻ. Tập này bỏ ra ngoài vô số nhà nên không phải là một khu phố. Lại là chuyện cột đèn: luật thứ ba chỉ nói đến hữu hạn khu.
:::

## Ghi chú lịch sử

**Một từ mới và một phần triệu mét.** Johann Benedict Listing làm luận án với Gauss, rồi năm 1834 ông đi Sicilia cùng một người bạn nghiên cứu núi lửa. Trên đường đi ông suy nghĩ về hình dạng, và năm 1836, trong một bức thư dài gửi người thầy dạy ông hồi còn đi học phổ thông, lần đầu tiên xuất hiện từ "tô pô". Năm 1847 ông đưa từ này lên nhan đề một cuốn sách. Ông viết rằng môn này nói về các quy luật của vị trí, "không để ý đến chuyện đo đạc hay số lượng". Cũng chính Listing đặt tên cho một phần triệu mét, gọi là một micron.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Johann Benedict Listing", MacTutor.*

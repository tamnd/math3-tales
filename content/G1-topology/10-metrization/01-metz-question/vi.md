---
title: Chiếc hộp rỗng
form: 2
---

Trên kệ hàng của ông Nagata có một chiếc hộp rỗng đã bán được mười một lần và bị trả lại cũng đúng mười một lần. Nhãn hộp ghi: *Thước dùng cho mọi thế giới*. Mười một vị khách đã mang hộp về nhà, và về đến thế giới của ai thì trong hộp cũng chẳng có gì dùng được. Ông Nagata làm nghề chế tạo thước. Sáng nào ông cũng phủi bụi chiếc hộp, phủi bên ngoài trước rồi đến bên trong, vì theo ông, chỗ nào không có gì thì bụi mới hiện ra rõ nhất.

Những chiếc hộp khác đều đầy. Có thước đo cánh kiến, có thước đo đường đi giữa hai ngôi sao, thứ gì người ta đo được thì ở đây đều có ngăn kéo riêng. Cửa hàng nằm giữa một hiệu sửa đồng hồ và một hiệu làm kính thiên văn. Ngay hôm đầu tiên đến Topolia, Oliver đã đi hỏi một cửa hàng như thế, vậy mà đến tận bây giờ cậu mới tìm ra.

Đọc xong cái nhãn, cậu đánh cuộc luôn. Trước khi cửa hàng đóng cửa, cậu sẽ có thứ để bỏ vào hộp, bằng không cậu chịu mất chiếc thước học trò, chiếc thước duy nhất của cậu. Ông Nagata bày chiếc thước ấy vào tủ kính làm tin và chúc cậu may mắn. Ông bảo cứ thong thả, ba chục năm nay cửa hàng chưa đóng cửa lần nào. "Đặt ra một khoảng cách thì chẳng mất công gì," ông nói. "Đặt ra một khoảng cách mà thành phố vẫn y nguyên như cũ, đó mới là nghề."

Oliver chưa từng nghe nói thước có thể làm hỏng một thành phố. Trong thành phố có cái gì mà thước lại làm hỏng được?

## Bốn lời hứa

Quy tắc của nghề được ép dưới tấm kính trên mặt quầy. Thước cho một thành phố $X$ là một quy tắc: cứ đưa ra hai nơi $x$ và $y$ thì quy tắc trả lời bằng một con số $d(x,y)$. Thước không nhất thiết phải làm bằng gỗ. Quy tắc ấy gọi là một **metric** nếu giữ đủ bốn lời hứa:

| Lời hứa | Viết bằng ký hiệu |
|---|---|
| Khoảng cách không bao giờ âm | $d(x,y)\ge0$ |
| Chỉ từ một nơi đến chính nơi đó mới là 0 | $d(x,y)=0$ khi và chỉ khi $x=y$ |
| Đi bao xa thì về bấy xa | $d(x,y)=d(y,x)$ |
| Đi vòng không bao giờ ngắn hơn | $d(x,z)\le d(x,y)+d(y,z)$ |

Có thước rồi thì quanh mỗi nơi $x$ vẽ được những **quả cầu**. Quả cầu $B(x,r)$ gồm mọi nơi cách $x$ một khoảng nhỏ hơn $r$. Dẹt như cái đĩa hay vuông như viên gạch thì vẫn cứ gọi là quả cầu.

Nhưng thành phố có một thứ của riêng mình, có từ trước mọi chiếc thước. Ở Topolia không ai hỏi bao xa. Người ta giữ một danh sách những tập **mở**, và trong một tập mở thì cư dân nào cũng còn một ít chỗ trống ở mọi phía. Danh sách ấy là **tô pô** $\mathcal T$ của thành phố. Nó cho biết ai ở gần ai, và những gì có thể tách rời nhau. (Danh sách nào cũng phải theo ba luật: tập rỗng và cả thành phố đều có tên trong đó, gộp các tập mở lại được một tập mở, và phần chung của hai tập mở cũng là tập mở.)

Đến lượt mình, chiếc thước cũng mang theo một danh sách. Đối với thước, một tập là mở nếu quanh mỗi nơi trong tập đều có một quả cầu, nhỏ mấy cũng được, nằm gọn trong tập ấy. Thế là có hai danh sách, một của thành phố và một của chiếc thước. Hai danh sách giống hệt nhau thì ta nói thước *vừa* với thành phố. Nếu khác nhau thì chiếc thước đã mở một chỗ vốn không mở, hoặc đóng một chỗ vốn đang mở. Đó là kiểu hỏng mà ông Nagata nói tới.

Thành phố nào có ít nhất một chiếc thước vừa với mình thì gọi là **khả metric**.

## Con quạ, người đưa thư và chiếc cần cẩu

Trên quầy có tấm bản đồ một thành phố cảng, phố xá chia thành những ô vuông đều nhau. Lò bánh ở $(0;\ 0)$. Ngọn hải đăng ở $(3;\ 4)$, nghĩa là sang đông ba ô và lên bắc bốn ô. Mỗi sáng bánh mì được đưa ra hải đăng theo một trong ba cách. Con quạ bay thẳng. Người đưa thư đi theo phố. Chiếc cần cẩu ngoài cảng có hai động cơ, một cái kéo sang đông, một cái kéo lên bắc, cả hai cùng chạy một lúc, nên đường của cần cẩu chỉ dài bằng phần dài hơn trong hai phần.

$$d_2=\sqrt{3^2+4^2}=5,\qquad d_1=3+4=7,\qquad d_\infty=\max(3;\ 4)=4.$$

![Hình 1. Cùng một ổ bánh mì ra hải đăng theo ba cách. Mỗi ô dài 1.](figs/01-vi.svg)

Oliver hỏi trong ba số ấy số nào mới là khoảng cách thật, vì cậu định bỏ chiếc thước ấy vào hộp. Nhưng cả ba đều giữ trọn bốn lời hứa, và cả ba đều đã đưa bánh đến nơi.

Quả cầu của ba chiếc thước trông không giống nhau. Lấy bán kính $1$ quanh lò bánh thì con quạ có một hình tròn, người đưa thư có một hình vuông đứng trên một góc, còn cần cẩu có một hình vuông nằm ngay ngắn. Alice vẽ tất cả lên một tờ giấy, hình nọ lồng trong hình kia. Đường của cần cẩu không bao giờ dài hơn đường của quạ, đường của quạ không bao giờ dài hơn đường của người đưa thư. Người đưa thư cộng hai phần lại, mà phần nào cũng không dài hơn đường của cần cẩu. Vậy với hai nơi bất kỳ

$$d_\infty\le d_2\le d_1\le2d_\infty,$$

và với ngọn hải đăng thì đó là $4\le5\le7\le8$. Thế nên quả cầu bán kính $\frac12$ của cần cẩu nằm trong quả cầu bán kính $1$ của người đưa thư, quả này nằm trong quả cầu của quạ, và quả của quạ lại nằm trong quả cầu bán kính $1$ của cần cẩu. Trong mỗi quả cầu của thước này đều có một quả cầu nhỏ hơn, cùng tâm, của thước kia. Tập nào còn chỗ trống cho mọi cư dân theo thước này thì cũng còn chỗ trống theo hai thước kia.

![Hình 2. Bốn quả cầu quanh lò bánh: cần cẩu bán kính 1, quạ bán kính 1, người đưa thư bán kính 1, cần cẩu bán kính một nửa. Quả sau nằm trong quả trước. Mép đứt nét là mép không thuộc tập, nên những quả cầu này là tập mở.](figs/02-vi.svg)

Ba chiếc thước mà chỉ một danh sách tập mở. Cả ba đều vừa với thành phố cảng. Ông Nagata còn có thể làm thêm ngay tại chỗ. Một chiếc thước nói gì cũng gấp đôi vẫn có đúng những quả cầu cũ, chỉ đổi số ghi bán kính. Một chiếc thước không bao giờ nói quá $1$, đường nào dài hơn cũng chỉ kêu $1$, vẫn giữ nguyên những quả cầu nhỏ, mà tập nào mở thì chỉ những quả cầu nhỏ quyết định. Vậy "khoảng cách là bao nhiêu" không phải câu hỏi về thành phố. "Có chiếc thước nào vừa không" thì đúng là câu hỏi về thành phố. Có ai uốn thành phố sang hình dạng khác mà không làm rách, uốn đi được và uốn về cũng được, thì chiếc thước cũ cứ thế đi theo từng nơi một, và lại vừa với hình dạng mới.

## Hai viên đá trong hộp diêm

Oliver bỏ cả ba chiếc thước vào hộp và xin nhận phần thắng. Ông Nagata lấy trong ngăn kéo ra một hộp diêm. Trong đó là trọn một thế giới chỉ có hai nơi, viên đá $a$ và viên đá $b$. Với hai viên đá, ba luật kia chỉ cho phép bốn danh sách.

| Các tập mở | Sống ở đó thì thế nào | Có thước vừa không? |
|---|---|---|
| $\varnothing$, $\{a;\,b\}$ | Thư gửi cho viên này bao giờ cũng là thư cho cả viên kia | không |
| $\varnothing$, $\{a\}$, $\{a;\,b\}$ | $a$ có cửa riêng, $b$ thì chưa có | không |
| $\varnothing$, $\{b\}$, $\{a;\,b\}$ | $b$ có cửa riêng, $a$ thì chưa có | không |
| $\varnothing$, $\{a\}$, $\{b\}$, $\{a;\,b\}$ | Mỗi viên một cửa riêng | có, $d(a,b)=1$ |

Hai viên đá trong hộp diêm sống theo danh sách thứ nhất. Tập mở nào chứa $a$ thì chứa luôn cả $b$, và từ thuở nào đến giờ chúng dùng chung một hộp thư. Oliver đặt cho chúng khoảng cách $1$, quả thật chẳng mất công gì. Nhưng khi ấy quả cầu tâm $a$ bán kính $\frac12$ chỉ có mỗi $a$, nên đối với thước thì $\{a\}$ là tập mở, mà danh sách không hề có tập này. Có lá thư gửi cho $a$, và $b$ không hay biết gì.

Cậu thử một phần trăm, rồi một phần triệu. Khoảng cách $r>0$ nào cũng vậy, quả cầu tâm $a$ bán kính $\frac r2$ chỉ có mỗi $a$. Còn khoảng cách $0$ thì lời hứa thứ hai đã cấm. Thế là hết số. Không chiếc thước nào vừa với thế giới này. Lỗi không phải ở chỗ hai viên đá có gì kỳ quặc. Chúng ở gần nhau quá, gần hơn mọi con số.

![Hình 3. Bốn danh sách cho hai viên đá. Mỗi đường đứt nét là mép của một tập mở. Chỉ ở thế giới cuối cùng, thước mới tách được hai viên đá mà không làm hỏng gì.](figs/03-vi.svg)

::: {.verse}
**Hộp thư chung**

| Có hai viên đá nhỏ
| Ở chung tự thuở nào.
| Một lá thư gõ cửa,
| Cả hai cùng ra chào.
|
| Rồi có người mang thước
| Đặt xuống: "Cách một thôi."
| Thư sau gõ một cửa,
| Viên kia đứng lẻ loi.
|
| "Thì xích gần thêm vậy,
| Một phần triệu là cùng!"
| Nhưng dù gần đến mấy
| Cũng hết đọc thư chung.
:::

Thế giới nào chỉ có hữu hạn nơi cũng gặp đúng chuyện ấy. Trong các khoảng cách giữa hai nơi khác nhau có một khoảng cách nhỏ nhất, và quả cầu có bán kính đúng bằng nó chỉ còn mỗi cái tâm. Vậy đối với thước thì nơi nào cũng tự mình là một tập mở, kéo theo tập nào cũng mở. Với ba viên đá, người ta lập được $29$ danh sách theo đúng ba luật, và chỉ một danh sách trong số đó có thước vừa.

## Thước nào cũng mang theo những gì

Vậy là không thể có thứ gì bỏ vào hộp mà dùng được cho *mọi* thế giới. Nhưng đã đánh cuộc thì phải theo, nên cô bé Alice hỏi một thế giới phải thế nào thì mới còn hy vọng. Cô không nhìn vào các thế giới. Cô nhìn vào những chiếc thước và ghi lại những gì chiếc thước nào cũng mang theo.

Trước hết, lấy hai nơi khác nhau $x$ và $y$, cách nhau $r$. Vẽ quanh mỗi nơi một quả cầu bán kính $\frac r2$. Nếu có nơi $z$ nằm trong cả hai quả thì đi vòng qua $z$ sẽ ngắn hơn $\frac r2+\frac r2=r$, mà lời hứa thứ tư không cho phép. Vậy đã có thước thì hai nơi khác nhau bao giờ cũng nằm được trong hai tập mở không chạm nhau. Thế giới như vậy gọi là **Hausdorff**. Ba thế giới đầu trong hộp diêm đều không phải.

Tiếp theo, vẽ quanh một nơi những quả cầu bán kính $1,\ \frac12,\ \frac13$ và cứ thế mãi. Tập mở nào chứa nơi ấy cũng chứa một trong những quả cầu này. Vậy ở mỗi nơi, chỉ cần một danh sách tập mở đánh số $1, 2, 3,\dots$ là đủ để nói thế nào là gần. Thế giới như vậy **thỏa tiên đề đếm được thứ nhất**.

Sau cùng, lấy hai tập đóng không chạm nhau. Tập đóng là tập mà tất cả phần nằm ngoài làm thành một tập mở. Mỗi nơi trong tập này cách tập kia một khoảng nào đó. Cho nơi ấy một quả cầu bán kính bằng nửa khoảng cách này. Gộp mọi quả cầu bên này lại, gộp mọi quả cầu bên kia lại, ta được hai tập mở, và chúng không chạm nhau, cũng vì lý do như trên. Thế giới như vậy gọi là **chuẩn tắc**.

![Hình 4. Ba thứ mà chiếc thước nào cũng mang theo: hai quả cầu bán kính bằng nửa khoảng cách, một danh sách quả cầu nhỏ dần, và hai tập mở bọc hai tập đóng. Mép liền nét là mép thuộc tập.](figs/04-vi.svg)

Đó là ba bài kiểm tra. Thế giới nào trượt một bài thì không có thước nào vừa, khỏi mất công thử. Oliver tin ngay cả chiều ngược lại: đỗ cả ba bài thì phải có thước. Ông Nagata đã chờ câu này từ trước, vì ai cũng tin như thế được chừng mười lăm phút.

## Phố Mũi Tên

Ông dẫn hai bạn ra cửa sau. Cửa sau mở ra **phố Mũi Tên**. Nhà cửa ở đây xếp thành hàng như các số trên một đường thẳng, nhưng cửa sổ nhà nào cũng nhìn sang phải. Cư dân $x$ chỉ cần có chỗ trống ở bên phải, ít mấy cũng được, còn bên trái thì chẳng ai cần. Vì vậy các tập mở ghép từ những đoạn phố $[a;\ b)$: nhà đầu $a$ thuộc đoạn phố, nhà cuối $b$ thì không, còn mọi nhà ở giữa đều thuộc.

Phố này đỗ cả ba bài. (Chứng minh phố chuẩn tắc thì mất công, ở đây ta chỉ nói vậy.) Phố còn có một danh sách những nơi mà đoạn phố nào cũng gặp, đó là các phân số, vì giữa hai số bất kỳ luôn có một phân số. Bây giờ giả sử có một chiếc thước vừa với phố. Vẽ quanh mỗi phân số các quả cầu bán kính $1,\ \frac12,\ \frac13,\dots$ Chừng ấy quả cầu vẫn còn đánh số được hết. Và tập mở nào cũng ghép được từ chúng: nếu trong tập ấy một cư dân có chỗ trống $r$ thì chọn bán kính $\frac1n$ nhỏ hơn $\frac r2$ và một phân số $q$ cách cư dân ấy chưa đến $\frac1n$. Quả cầu $B(q,\frac1n)$ chứa cư dân ấy và không chìa ra ngoài tập mở.

Vậy chỉ một danh sách tập mở đánh số được là đủ để ghép ra mọi tập mở của phố. Nhưng thật ra lại không đủ. Mỗi cư dân $x$ đòi trong danh sách một tập chứa $x$ và nằm gọn trong $[x;\ x+1)$. Trong tập ấy, $x$ là nhà đầu tiên. Vậy hai cư dân khác nhau không bao giờ dùng chung một tập, và danh sách phải dài bằng cả con phố. Mà các số trên một đường thẳng thì không thể viết hết ra thành một danh sách đánh số, điều Georg Cantor đã tìm ra từ lâu. Vì thế không có thước nào vừa với phố Mũi Tên.

![Hình 5. Phố Mũi Tên. Ba cư dân, mỗi người đòi một đoạn phố có chỗ trống ở bên phải. Đoạn nào cũng có nhà đầu tiên khác nhau, nên ba cư dân cần ba đoạn.](figs/05-vi.svg)

Trông con phố như một đường thẳng, và cầm thước của Oliver thì đo từ đầu đến cuối phố vẫn được. Nhưng với chiếc thước ấy, ai cũng cần chỗ trống ở cả hai phía, và đoạn phố $[a;\ b)$ sẽ không mở nữa. Chiếc thước sẽ bảo cư dân rằng cửa sổ nhà họ không có ở đó.

## Con đường đã đi

![Hình 6. Từ bốn lời hứa đến phố Mũi Tên.](figs/06-vi.svg)

Alice chép mấy câu này vào mặt sau cái nhãn:

::: {.verse}
**Gửi quý khách**

| Bánh mì bảy, bốn hay năm,
| Cả ba chiếc thước vẫn nằm vừa khuôn.
| Đá hai viên, cửa chung luôn,
| Muốn chia đôi chúng, thước buồn bỏ đi.
| Phố kia thi đỗ ba kỳ,
| Mà bao nhiêu thước, thước gì cũng sai.
| Hộp còn để ngỏ, ngày mai
| Lấy gì làm thước cho ai bây giờ?
:::

Oliver đã biết phải tránh những thế giới nào. Biết thế thì hộp vẫn chưa đầy. Chiếc thước học trò nằm trong tủ kính, và khách qua đường bắt đầu hỏi giá. Ông Nagata lay cái ngăn kéo cổ nhất cửa hàng để tìm một bản vẽ nhiều năm rồi chưa dùng tới. Ông bảo thước tốt là thước làm từ những gì thành phố đã có sẵn. Nhưng thành phố chỉ có các tập mở, chẳng có khoảng cách nào cả. Khi chưa có gì để đo, thì lấy gì mà đo?

## Bí mật toán học

> **Metric:** hàm $d$ trên tập $X$ thỏa mãn $d(x,y)\ge0$; $d(x,y)=0$ khi và chỉ khi $x=y$; $d(x,y)=d(y,x)$; và $d(x,z)\le d(x,y)+d(y,z)$. Quả cầu là $B(x,r)=\{y\in X:d(x,y)<r\}$. Tập $U$ là mở theo $d$ nếu với mỗi $x\in U$ có một $r>0$ sao cho $B(x,r)\subseteq U$.
>
> **Không gian khả metric:** không gian $(X,\mathcal T)$ có một metric $d$ mà các tập mở theo $d$ đúng là các tập trong $\mathcal T$. Khi đó $d$ tương thích với $\mathcal T$. Nếu $d$ tương thích thì $2d$ và $\min(d,1)$ cũng tương thích. Không gian đồng phôi với một không gian khả metric thì khả metric.
>
> **Điều kiện cần:** không gian khả metric là Hausdorff, thỏa tiên đề đếm được thứ nhất và chuẩn tắc. Nếu có một tập đếm được trù mật thì không gian ấy có một cơ sở đếm được.
>
> **Chưa phải điều kiện đủ:** đường thẳng Sorgenfrey, với cơ sở gồm các đoạn $[a;\ b)$, là Hausdorff, thỏa tiên đề đếm được thứ nhất, chuẩn tắc và có một tập đếm được trù mật, nhưng không khả metric.

Ký hiệu $x\in U$ nói rằng $x$ là một phần tử của $U$, còn $B\subseteq U$ nói rằng mọi phần tử của $B$ đều nằm trong $U$. Một tập là đếm được nếu có thể đánh số các phần tử $1, 2, 3,\dots$ Một tập là trù mật nếu tập mở nào khác rỗng cũng chứa một phần tử của tập ấy. Cơ sở là một họ tập mở mà gộp lại thì ra được mọi tập mở khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Metric | Bốn lời hứa dưới tấm kính | Biết thứ gì được gọi là khoảng cách |
| Thước vừa với thành phố | Hai danh sách giống hệt nhau | Đo mà không làm hỏng |
| $d_\infty\le d_2\le d_1\le2d_\infty$ | Bốn quả cầu lồng vào nhau | Thấy rằng ba thước chỉ cho một danh sách |
| Khả metric | Hai viên đá chung một hộp thư, không số nào chen vào giữa được | Hỏi về thành phố, thay vì hỏi về từng chiếc thước |
| Điều kiện cần | Hai quả cầu bán kính bằng nửa khoảng cách | Tìm ra những thành phố khỏi phải thử |
| Phố Mũi Tên | Con phố mà cửa sổ nào cũng nhìn sang phải | Nhớ rằng đỗ cả ba bài vẫn chưa đủ |

## Thử nghĩ xem

1. Người đưa thư lười đi, bèn lấy $\min(d_1,1)$ làm khoảng cách của mình. Bây giờ từ lò bánh ra hải đăng là bao xa? Những tập mở nào đã thay đổi?
2. Trong hộp diêm, xét danh sách thứ hai, ở đó chỉ $a$ có cửa riêng. Thế giới ấy trượt bài kiểm tra nào, và vì sao?
3. Vì sao một thế giới có mười nơi chỉ có một cách duy nhất để đỗ cả ba bài?

::: {.answers}
**Lời giải.** 1. Là $1$, vì $7$ lớn hơn $1$. Không tập mở nào thay đổi. Mọi quả cầu bán kính không quá $1$ vẫn y như cũ, mà muốn biết tập nào mở thì chỉ cần những quả cầu nhỏ. 2. Thế giới ấy không phải Hausdorff. Tập mở duy nhất chứa $b$ là cả thế giới, mà trong đó có $a$. 3. Nếu thế giới ấy là Hausdorff thì với mỗi nơi $x$, từng nơi trong chín nơi còn lại đều nằm ngoài một tập mở nào đó chứa $x$. Phần chung của chín tập mở này là tập mở và chỉ có mỗi $x$. Vậy nơi nào cũng tự mình là một tập mở, và mọi tập đều mở. Đó là thế giới của chiếc thước nói $1$ cho mọi cặp nơi khác nhau.
:::

## Ghi chú lịch sử

**Hai ông Nagata.** Ông Nagata làm thước là nhân vật tưởng tượng. Ngoài đời có nhà toán học Nhật Bản Jun-iti Nagata (1925 đến 2007). Năm 1950, tập san một viện của Đại học Thành phố Osaka in bài báo của ông, tên là "Về một điều kiện cần và đủ để khả metric". Điều kiện cần là điều kiện mà không gian khả metric nào cũng phải có. Điều kiện đủ là điều kiện mà không gian nào có thì chắc chắn khả metric. Đến đây Oliver mới gặp loại thứ nhất. Điều kiện của Nagata thuộc cả hai loại cùng lúc, và truyện cuối chương sẽ kể về điều kiện ấy. Năm 1951, Yurii Smirnov ở Nga và R. H. Bing ở Mỹ cũng công bố những điều kiện như vậy, mỗi người tự tìm ra lấy.

*Nguồn: R. Gardner, "Section 40. The Nagata-Smirnov Metrization Theorem", bài giảng, East Tennessee State University, 2016.*

**Khoảng cách chưa có tên.** Ngày 2 tháng 4 năm 1906, Maurice Fréchet nộp luận án. Trong đó ông đưa ra những không gian mà điểm là gì cũng được, chỉ cần biết khoảng cách giữa các điểm. Ông không gọi đó là không gian metric. Cái tên này là của Felix Hausdorff, người đã in năm 1914 một cuốn sách lớn về tập hợp, trong có lý thuyết về không gian tô pô và không gian metric, dựng trên công trình của Fréchet và những người khác. Từ đó, hai danh sách trong truyện này, một của thành phố và một của chiếc thước, cùng nằm trong một cuốn sách, và người ta có thể hỏi khi nào chúng trùng nhau.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Maurice René Fréchet" và "Felix Hausdorff", MacTutor.*

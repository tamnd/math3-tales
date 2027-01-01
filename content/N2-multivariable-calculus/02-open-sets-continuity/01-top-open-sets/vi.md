---
title: Trong, ngoài hay ngay trên rào
form: 2
quote: "Tôi luôn đứng phía bên kia hàng rào. Bên nào là bên kia thì chúng tôi chưa thống nhất."
by: "Một con cừu, khi được hỏi"
---

Mỗi tháng, làng thu của bác chăn cừu một xu cho mỗi con vật ở trong đồng cỏ của bác, và trong cả đàn chỉ có con dê là không mất xu nào. Được như vậy là nhờ chỗ nó thích ngồi.

Người giữ sổ của làng hẹn trưa nay phải có danh sách. Tối qua bác chăn cừu đã viết xong: mười bảy con cừu, một con dê, con nào đứng chỗ nào đều ghi đủ. Đêm đến, con dê ăn mất tờ danh sách. Thế là cô bé Alice và cậu bạn Oliver, đang lên núi chơi một tuần, được phát mỗi người một cây bút chì để đi ghi lại từ đầu.

Khổ nỗi sương mù phủ kín đồng cỏ, dày đến mức phải va vào con cừu rồi mới nhìn thấy nó. Hàng rào thì chẳng ai thấy cả. Mà làm sao biết một con vật có ở trong hay không, khi không nhìn thấy cái mà nó đang ở trong?

Bác chăn cừu vốn điềm đạm, lại đã bị hỏi câu này nhiều lần, phần lớn là do cừu hỏi. Bác với tay lấy cuộn dây treo trên đinh.

## Mỗi con cừu một sợi dây

Đồng cỏ hình tròn. Chính giữa có một cây cọc, hàng rào chạy vòng quanh, cách cọc $100$ bước. Alice ghi mỗi chỗ bằng hai số: cách cọc giữa bao nhiêu bước về phía đông, bao nhiêu bước về phía bắc. Về phía tây và phía nam thì thêm dấu trừ. Khoảng cách đến cọc giữa tính theo Pythagoras như ở Chương 1: con cừu ở $(-30;\ 40)$ cách cọc $\sqrt{30^2+40^2}=50$ bước.

Bác chăn cừu đưa cho Oliver một đầu dây, bảo cậu đứng cạnh con cừu ấy. Bác cầm đầu kia, kéo căng ra, rồi đi một vòng quanh cả người lẫn cừu. Đi hết vòng mà không đụng hàng rào. Riêng điều ấy mới chỉ cho biết hàng rào không ở gần, vì người đứng bên ngoài cũng có thể đi trọn một vòng mà chẳng đụng gì. Nhưng phía trong rào cỏ bị cừu gặm ngắn, còn phía ngoài cỏ cao đến đầu gối. Bác cúi nhìn đôi giày của mình: cỏ ngắn. Vậy là cả mảng cỏ tròn mà sợi dây vừa quét qua đều thuộc đồng cỏ, và con cừu muốn nhích sang phía nào một chút cũng vẫn còn ở nhà.

"Thế là nó ở trong," bác nói, và Alice ghi vào sổ.

Đến con cừu thứ ba, bác dùng sợi dây $10$ bước và đâm sầm vào hàng rào. Vậy là sợi dây dài quá. Đổi sang dây $4$ bước thì bác đi trọn một vòng, không vướng gì.

| Con cừu | Chỗ đứng | Cách cọc giữa (bước) | Còn cách hàng rào (bước) | Sợi dây dùng được (bước) |
|---|---|---:|---:|---:|
| 1 | $(-30;\ 40)$ | 50 | 50 | 40 |
| 2 | $(64;\ -48)$ | 80 | 20 | 15 |
| 3 | $(-57;\ -76)$ | 95 | 5 | 4 |
| 4 | $(79{,}2;\ 59{,}4)$ | 99 | 1 | 1/2 |

![Hình 1. Tấm bản đồ mà bác chăn cừu thuộc nằm lòng. Mỗi vòng tròn là một sợi dây dùng được. Vòng của con cừu 4 nhỏ quá nên được vẽ lại ở bên phải, to gấp hai mươi lần.](figs/01-vi.svg)

Oliver đang rét. Cậu đề nghị từ giờ cứ dùng dây nửa bước cho tất cả, vì dây ấy chắc chắn đủ ngắn. Không may cho cậu, con cừu kế tiếp đã rướn sang phía cỏ bên ngoài, đứng cách cọc giữa những $99{,}9$ bước, chỉ còn cách rào một phần mười bước. Không có sợi dây nào đủ ngắn cho mọi chỗ trong đồng cỏ. Nhưng chỗ nào cũng có sợi dây của riêng mình, và bác chăn cừu chỉ cần có thế.

Gom một số chỗ bất kỳ lại, ta được một **tập hợp**. Trong toán học, mỗi chỗ gọi là một **điểm**. Đồng cỏ này, không kể đường hàng rào, là một tập hợp thuộc loại đặc biệt. Một tập hợp gọi là **tập mở** nếu quanh mỗi chỗ của nó đều có một vòng tròn mà cả hình tròn bên trong vòng ấy nằm trọn trong tập hợp. Vòng tròn nhỏ bao nhiêu cũng được, và mỗi chỗ có thể dùng một vòng khác nhau. Hình tròn tâm $a$, bán kính $r$, không kể đường viền, viết là $B(a,r)$ và gọi là **quả cầu mở**. Trên đồng cỏ phẳng thì đó chỉ là hình tròn, còn trong không gian, vẫn định nghĩa ấy cho ta một quả cầu thật.

Chữ "mở" ở đây không dính dáng gì đến cửa. Từ mỗi điểm của một tập mở, ta nhích một chút về phía nào cũng vẫn còn ở trong tập hợp. Đến Chương 4 ta sẽ cần đúng điều này, khi so độ cao ở một chỗ với độ cao ở khắp xung quanh.

## Vì sao lúc nào cũng có dây

Bốn con cừu trong bảng cùng con vừa rồi chưa phải là cả đồng cỏ, mà cũng chẳng ai đi vòng quanh được vô số chỗ trước giờ trưa. Cần một lý do dùng được cho tất cả.

Hãy xem con cừu 2. Nó cách cọc giữa $80$ bước, nên còn dư $20$ bước. Chọn một chỗ bất kỳ cách nó chưa đến $20$ bước. Đi từ cọc đến con cừu, rồi từ con cừu đến chỗ ấy, thì tổng cộng chưa đến $80+20=100$ bước. Mà đi thẳng từ cọc đến chỗ ấy thì không dài hơn, vì đường vòng không bao giờ ngắn hơn đường thẳng. Đó là **bất đẳng thức tam giác** của Chương 1. Vậy chỗ ấy cách cọc chưa đến $100$ bước, tức là nằm trong đồng cỏ.

![Hình 2. Đi vòng qua con cừu còn chưa đến 100 bước, mà đi thẳng thì không dài hơn đi vòng.](figs/02-vi.svg)

Lý do này không cần đến riêng số $80$. Nếu chỗ $a$ cách cọc một khoảng $\lVert a\rVert$ nhỏ hơn $100$, thì từ đó đến rào còn $r=100-\lVert a\rVert$. Mỗi chỗ $x$ trong hình tròn $B(a,r)$ đều có

$$\lVert x\rVert\le\lVert a\rVert+\lVert x-a\rVert<\lVert a\rVert+r=100$$

Vậy đồng cỏ tròn không kể hàng rào là tập mở. Sẽ không bao giờ có con cừu nào ở trong đó mà thiếu dây.

## Con dê không có dây

Con dê đang ngồi trên một cây cọc của hàng rào, ở $(60;\ 80)$. Nó cách cọc giữa $\sqrt{60^2+80^2}=100$ bước, không hơn không kém. Bác chăn cừu thử dây $10$ bước, rồi dây $1$ bước, rồi một mẩu dây dài bằng ngón tay.

| Sợi dây | Một chỗ trong vòng, gần cọc giữa hơn | Cách cọc giữa | Một chỗ trong vòng, xa cọc giữa hơn | Cách cọc giữa |
|---|---|---:|---|---:|
| 10 | $(57;\ 76)$ | 95 | $(63;\ 84)$ | 105 |
| 1 | $(59{,}7;\ 79{,}6)$ | 99,5 | $(60{,}3;\ 80{,}4)$ | 100,5 |
| 1/10 | $(59{,}97;\ 79{,}96)$ | 99,95 | $(60{,}03;\ 80{,}04)$ | 100,05 |

Dây ngắn đến đâu cũng vậy: đi nửa sợi dây về phía cọc giữa là vào đồng cỏ, đi nửa sợi dây về phía ngược lại là ra ngoài. Chỗ như thế gọi là nằm trên **biên** của tập hợp: mọi hình tròn quanh nó, lớn hay nhỏ, đều có chỗ thuộc tập hợp và có chỗ không thuộc. Biên của tập hợp $A$ viết là $\partial A$. (Ở Chương 4, chữ d cong này sẽ mang một nghĩa khác hẳn.)

![Hình 3. Cây cọc của con dê nhìn qua ba chiếc kính lúp. Nhìn gần đến mấy thì hai bên hàng rào vẫn đều có cỏ. Chỉ có hàng rào là trông thẳng hơn.](figs/03-vi.svg)

Bỗng có tiếng "be be" ở $(75;\ 100)$. Chỗ ấy cách cọc giữa $125$ bước, nên cũng theo lý lẽ đường vòng, sợi dây $20$ bước quanh con vật này không chạm vào đồng cỏ, cũng không chạm vào hàng rào. Đó là cừu nhà khác.

Vậy mỗi chỗ trên đời thuộc đúng một trong ba loại. Có dây nằm trọn bên trong, hoặc có dây nằm trọn bên ngoài, hoặc sợi dây nào cũng dính cả hai bên. Làng chỉ thu tiền loại thứ nhất, còn loại thứ ba thì sổ của làng không có chữ nào để gọi.

::: {.verse}
**Dê ngồi trên rào**

| Cừu trong rào bước thảnh thơi,
| Nhích sang bốn phía vẫn nơi cỏ nhà.
| Cừu ngoài cũng bước gần xa,
| Vẫn trên đất lạ, chưa qua lối vào.
| Quanh dê, dây ngắn thế nào
| Cũng ôm cỏ nọ, cũng bao cỏ này.
| Dê kêu: "Tôi đứng đâu đây?"
| Bác chăn nhìn sổ trên tay, trả lời:
| "Sổ không có chỗ dê ngồi,
| Miễn cho tiền cỏ, miễn mời bữa trưa."
:::

## Đường rào là của ai?

Con dê có thuộc đồng cỏ không? Không sợi dây nào trả lời được. Dải cỏ ngay dưới chân rào thuộc đồng cỏ hay không là do tờ giấy thuê đất đã ký. Trên bản đồ của chúng ta, nét đứt nghĩa là "không kể rào", nét liền nghĩa là "kể cả rào". Hai trường hợp có chung một biên, vẫn là đường tròn ấy. Chỉ khác nhau một điều: biên là của ai.

Một tập hợp gọi là **tập đóng** nếu nó chứa toàn bộ biên của mình. Đứng từ phía bên kia mà nói thì cũng thế: tập hợp là đóng nếu tất cả những gì nằm ngoài nó là một tập mở. Thật vậy, nếu tập hợp đã giữ hết biên, thì một chỗ ở ngoài không nằm trên biên, nên có một sợi dây nằm trọn bên ngoài, như con cừu nhà khác. Còn nếu mọi chỗ ở ngoài đều có sợi dây như thế, thì không chỗ nào ở ngoài nằm trên biên được.

![Hình 4. Hai lần cùng một biên. Bên trái, biên không thuộc đồng cỏ. Bên phải, biên thuộc đồng cỏ. Ở cả hai hình, con cừu bên ngoài đều có dây.](figs/04-vi.svg)

Khi hàng rào thuộc đồng cỏ, con dê ngồi trên đất nhà mà vẫn không mất tiền, vì nó thuộc tập hợp nhưng không ở phần bên trong. Nó không có dây, nên đồng cỏ kể cả rào không phải là tập mở. Đến đây dễ tưởng rằng tập hợp nào cũng hoặc đóng hoặc mở. Nhưng có tập hợp không đóng mà cũng không mở, lại có tập hợp vừa đóng vừa mở.

| Tập hợp | Giữ phần nào của biên | Mở? | Đóng? |
|---|---|---|---|
| Đồng cỏ tròn không kể rào | không giữ gì | có | không |
| Đồng cỏ tròn kể cả rào | giữ hết | không | có |
| Dải đất dài vô tận giữa hai bờ giậu, chỉ giữ bờ bên phải | giữ một trong hai đường | không | không |
| Xứ sở trải ra vô tận mọi phía | không có biên | có | có |
| Một cây cọc, xem như một điểm | giữ hết: cọc là biên của chính nó | không | có |

Viết bằng số, dải đất gồm mọi chỗ $(x;\ y)$ với $0<x\le10$. Con cừu ở $x=10$ thuộc dải đất mà không có dây. Con cừu ở $x=0$ không thuộc dải đất, và cũng không có dây.

![Hình 5. Dải đất không mở mà cũng không đóng. Hai con cừu đứng trên hai bờ giậu đều không có dây.](figs/05-vi.svg)

Tập hợp không có chỗ nào, viết là $\varnothing$ và gọi là tập rỗng, cũng không có biên, nên vừa mở vừa đóng.

## Phần trong lớn nhất, tấm bọc nhỏ nhất

Tập hợp lôi thôi đến mấy cũng kèm theo hai tập hợp gọn gàng. Bỏ đi mọi chỗ nằm trên biên thì còn lại **phần trong** $\operatorname{int}A$, gồm tất cả những chỗ có dây trong $A$. Còn thêm vào toàn bộ biên thì được **bao đóng** $\overline A$.

Phần trong là tập mở. Thật vậy, nếu một chỗ có dây trong $A$ thì mỗi chỗ trong hình tròn của sợi dây ấy lại có một sợi dây ngắn hơn nằm trong chính hình tròn đó, như ở đồng cỏ tròn, nên cả hình tròn thuộc phần trong. Bao đóng là tập đóng, vì những gì nằm ngoài nó chính là phần trong của phía bên ngoài $A$, mà phần trong thì mở.

Phần trong còn là tập mở lớn nhất nằm trong $A$, vì mỗi chỗ của một tập mở nằm trong $A$ đều có dây trong tập mở ấy, tức là có dây trong $A$. Áp dụng đúng lý lẽ ấy cho phía bên ngoài, ta thấy bao đóng là tập đóng nhỏ nhất chứa $A$. Tập hợp nào bằng phần trong của mình thì mở, tập hợp nào bằng bao đóng của mình thì đóng.

![Hình 6. Một đồng cỏ chỉ giữ nửa phía nam của hàng rào, cùng với phần trong, bao đóng và biên của nó. Hàng dưới là một lối đi mảnh như một đường kẻ. Chấm trắng là đầu mút không thuộc lối đi.](figs/06-vi.svg)

Oliver thích nhất lối đi ở hàng dưới. Lối đi mảnh như một đường kẻ và thiếu mất điểm cuối ở phía đông. Phần trong của lối đi là tập rỗng, vì hình tròn nào quanh một chỗ trên lối đi cũng lấn ra hai bên. Cứ tính mỗi con vật ở phần trong một xu thì ở đây chẳng bao giờ thu được xu nào, dù cả đàn có thể đứng nối đuôi nhau trên đó.

## Nhiều đồng cỏ

Bác chăn cừu mơ có thêm đồng cỏ. Ghép hai đồng cỏ mở, hay vô số đồng cỏ mở, thì được một tập hợp vẫn mở: mỗi chỗ thuộc ít nhất một đồng cỏ trong số đó, và ở đó nó đã có dây.

Với phần chung của hai đồng cỏ thì phải để ý một chút. Nếu một chỗ có dây $3$ bước trong đồng cỏ này và dây $1$ bước trong đồng cỏ kia, thì sợi ngắn hơn dùng được cho cả hai. Hai đồng cỏ hay hai trăm đồng cỏ đều được, vì trong hữu hạn sợi dây luôn có sợi ngắn nhất. Trong vô số sợi dây thì có khi không có sợi ngắn nhất. Hãy lấy những hình tròn mở quanh cọc giữa với bán kính $1$, $\frac12$, $\frac13$, $\frac14$, ... Chỗ cách cọc $0{,}3$ bước bị loại ở hình tròn thứ tư, vì $\frac14<0{,}3$, và mọi chỗ khác cọc sớm muộn cũng bị loại như thế. Chỉ còn cây cọc là nằm trong tất cả, mà một cây cọc thì không phải là tập mở.

![Hình 7. Mỗi hình tròn này đều mở, còn phần chung của tất cả chỉ là một điểm.](figs/07-vi.svg)

Với tập đóng, hãy nhìn phía bên ngoài, vì phía ấy là tập mở. Một chỗ nằm ngoài phần chung của các tập đóng nếu nó nằm ngoài ít nhất một tập trong số đó. Vậy là các phía bên ngoài được ghép lại, và kết quả là tập mở. Do đó phần chung của bao nhiêu tập đóng cũng đóng. Còn khi ghép hai tập đóng, một chỗ nằm ngoài tập ghép nếu nó nằm ngoài cả hai. Lần này ta lấy phần chung của các phía bên ngoài, và với hữu hạn tập thì phần chung ấy mở. Do đó ghép hữu hạn tập đóng thì được tập đóng. Ghép vô số tập đóng thì chưa chắc: các hình tròn kể cả viền, bán kính $\frac12$, $\frac23$, $\frac34$, ... ghép lại thành hình tròn mở bán kính $1$, và không hình nào trong số đó chạm tới viền của hình tròn này.

Thế nếu sợi dây của bác quét ra hình vuông chứ không phải hình tròn thì sao? Trong mỗi hình tròn đều có một hình vuông nhỏ hơn, trong mỗi hình vuông đều có một hình tròn nhỏ hơn. Chỗ nào có hình vuông thì cũng có hình tròn, và ngược lại. Những chỗ ở trong vẫn ở trong, những chỗ trên biên vẫn trên biên.

## Con đường đã đi

![Hình 8. Năm câu hỏi của buổi sáng và câu trả lời tìm được.](figs/08-vi.svg)

Đến trưa, danh sách mới đã xong: mười bảy con cừu ở trong, một con dê trên biên, một con cừu lạ ở ngoài. Suốt buổi sáng, chưa lần nào có ai thấy được cả hàng rào lẫn cọc giữa cùng một lúc. Muốn trả lời chỉ cần một chỗ đứng, một sợi dây và một lần nhìn xuống cỏ. Chẳng ai phải nhìn thấy gì xa hơn mũi giày của mình.

Chiều xuống, con dê rời cây cọc đi dạo. Từ đâu đó trong sương vẳng lại tiếng chuông trên cổ nó, một lúc sau lại một tiếng nữa, gần hơn một chút. Làm sao nói được rằng một vật đang tiến đến một chỗ nào đó, nếu ta chẳng bao giờ thấy nó đến nơi? Đó là chuyện của truyện sau.

## Bí mật toán học

> **Quả cầu mở:** $B(a,r)=\{x:\lVert x-a\rVert<r\}$ với $r>0$.
>
> **Tập mở:** $U$ là tập mở nếu với mỗi $a\in U$ có một số $r>0$ sao cho $B(a,r)\subseteq U$.
>
> **Tập đóng:** $A$ là tập đóng nếu phần bên ngoài $\mathbb R^n\setminus A$ là tập mở.
>
> **Biên:** $a\in\partial A$ nếu mỗi quả cầu $B(a,r)$ đều có điểm thuộc $A$ và có điểm không thuộc $A$.
>
> **Phần trong và bao đóng:** $\operatorname{int}A=A\setminus\partial A$ và $\overline A=A\cup\partial A$. Vậy $A$ mở khi và chỉ khi $A=\operatorname{int}A$, và đóng khi và chỉ khi $A=\overline A$.
>
> **Ghép lại, lấy phần chung:** hợp của bao nhiêu tập mở cũng là tập mở, và giao của hữu hạn tập mở là tập mở. Giao của bao nhiêu tập đóng cũng là tập đóng, và hợp của hữu hạn tập đóng là tập đóng.

Cách đọc các ký hiệu: $\mathbb R^n$ là tập hợp mọi điểm ghi bằng $n$ số, nên đồng cỏ nằm trong $\mathbb R^2$. Ký hiệu $\lVert x-a\rVert$ là khoảng cách từ $a$ đến $x$. Dấu ngoặc $\{x:\dots\}$ nghĩa là "tất cả các $x$ thỏa mãn điều này". Ký hiệu $\in$ đọc là "thuộc", $\subseteq$ là "nằm trọn trong". Ký hiệu $\cup$ ghép hai tập hợp lại, gọi là hợp. Phần chung của hai tập hợp gọi là giao. Còn $\setminus$ là lấy tập hợp đứng trước bỏ đi những chỗ thuộc tập hợp đứng sau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tập mở | Con cừu nào cũng có sợi dây riêng | Biết rằng có thể nhích một chút về mọi phía |
| Biên | Con dê trên cọc rào | Tìm những chỗ mà sợi dây nào cũng dính cả hai bên |
| Tập đóng | Nét liền trên bản đồ | Biết rằng biên cũng thuộc tập hợp |
| Phần trong, bao đóng | Bỏ biên đi, thêm biên vào | Từ tập hợp lôi thôi có được tập hợp gọn gàng |
| Bất đẳng thức tam giác | Đường vòng qua con cừu 2 | Chứng minh một lần cho mọi chỗ |
| Các hình tròn 1, 1/2, 1/3, ... | Chỉ còn lại cây cọc | Nhớ rằng vô số sợi dây có thể không có sợi ngắn nhất |

## Thử nghĩ xem

1. Bác chăn cừu nhổ cọc giữa ra khỏi hình tròn mở bán kính $1$. Phần còn lại có mở không? Chỗ $(0{,}3;\ 0{,}4)$ dùng được sợi dây nào?
2. Lấy mọi chỗ có hai tọa độ là số nguyên, tức là các góc ô trên một tờ giấy kẻ ô rộng vô tận. Tập hợp này mở hay đóng?
3. Giữa hai số khác nhau bất kỳ luôn có một phân số, và cũng luôn có một số không phải là phân số. Biên của tập hợp mọi chỗ $(x;\ y)$ mà cả $x$ và $y$ đều là phân số là gì?

::: {.answers}
**Lời giải.** 1. Có. Chỗ ấy cách tâm $0{,}5$ bước và cách viền $0{,}5$ bước, nên mọi sợi dây không dài quá $0{,}5$ bước đều tránh được cả hai. Nói chung, sợi dây là số nhỏ hơn trong hai khoảng cách ấy. 2. Đóng và không mở. Không hình tròn nào quanh một góc ô chỉ gồm toàn góc ô. Còn quanh mỗi chỗ khác đều có một hình tròn dừng lại trước góc ô gần nhất. 3. Cả mặt phẳng. Hình tròn nào, đặt ở đâu, cũng có chỗ thuộc tập hợp và có chỗ không thuộc. Phần trong là tập rỗng, còn bao đóng là cả mặt phẳng.
:::

## Ghi chú lịch sử

**Tập đóng và quả cầu mở.** Georg Cantor dùng cụm từ "ensemble fermé", nghĩa là tập đóng, trong một bài báo tiếng Pháp đề ngày 4 tháng 3 năm 1884. Từ dành cho loại kia đến muộn hơn. Năm 1899, René Baire phân biệt "sphère fermée" với "sphère ouverte", tức quả cầu đóng với quả cầu mở, và ông gọi một miền là mở nếu quanh mỗi điểm của miền có một quả cầu nằm trọn trong đó. Theo Dave L. Renfro, đây có lẽ là lần đầu tiên thuật ngữ này xuất hiện.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", các mục về closed set và open set, MacTutor.*

**Trên vạch là trong vòng.** Trong bóng đá, câu hỏi của con dê cũng được giải quyết trên giấy. Luật số 1 nói về các vạch kẻ trên sân: vạch thuộc về khu vực mà nó bao quanh. Vì thế, phạm lỗi ngay trên vạch của vòng cấm được tính là phạm lỗi trong vòng cấm. Nói theo lời của truyện này, vòng cấm là một tập đóng.

*Nguồn: The International Football Association Board, "Laws of the Game", Luật 1.*

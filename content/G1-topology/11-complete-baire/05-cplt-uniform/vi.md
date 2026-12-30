---
title: Dải vải dọc theo đường chéo
form: 2
quote: "Giặt riêng. Màu thì bền. Số ki-lô-mét có thể phai."
by: "Nhãn giặt trên tấm bảng khoảng cách"
---

Sau mười một năm đi đường, chiếc áo khoác của ông Baire được đem giặt, và không ai nghĩ tới chuyện lục túi trước. Vớt áo ra khỏi chậu thì vớt được thêm một miếng vải vuông. Ông Baire nhìn thấy, mặt tái đi. Đó là tấm bảng khoảng cách của ông.

Sách đi đường loại tốt thường có một tấm bảng như thế ở trang cuối. Các nơi trên đường xếp dọc cạnh dưới, rồi cũng các nơi ấy xếp dọc cạnh trái, từ dưới lên trên. Muốn biết từ nơi $x$ tới nơi $y$ bao xa, bạn sang phải tới $x$, rồi lên cao tới $y$. Con số nằm ở đó. Trên tấm bảng của ông Baire, có người còn cẩn thận tô màu các con số: khoảng cách dưới $1$ ki-lô-mét tô màu cam, dưới nửa ki-lô-mét tô cam đậm hơn, và cứ thế. Các con số đã trôi theo nước xà phòng. Màu thì không phai.

Người giặt là Oliver. Cậu hỏi tấm bảng giờ còn dùng được vào việc gì. Tối hôm trước cậu còn hỏi có thứ gì nằm giữa cây thước và các tập mở không. Cậu chưa biết rằng mình vừa vớt được nó ra khỏi chậu.

## Màu còn biết những gì

Mỗi điểm trên miếng vải là một cặp hai nơi. Dọc theo đường chéo là các cặp $(x;x)$, tức mỗi nơi đi với chính nó. Các cặp cách nhau dưới $1$ làm thành một dải dọc theo đường chéo. Bên trong dải ấy, các cặp cách nhau dưới $\frac12$ làm thành một dải chỉ rộng bằng một nửa.

![Hình 1. Tấm bảng sau khi giặt. Hai dải màu cam là các cặp cách nhau dưới 1 và dưới 1/2. Hai dải này mở nên mép vẽ nét đứt. Phía trên x là mọi nơi ở gần x theo nghĩa của dải rộng.](figs/01-vi.svg)

Từ một nơi $x$, bạn hãy đi thẳng lên và xem những $y$ nào có màu. Đó là các nơi ở gần $x$. Vậy mỗi dải cho mỗi nơi một vùng quanh nó, và từ các vùng ấy ta biết tập nào là mở. Các tập mở qua được chậu giặt.

Nhưng các dải còn biết nhiều hơn. Danh sách các tập mở nói được thế nào là tiến lại gần một nơi. Nó không nói được rằng Alice đứng gần ông Baire ở đây cũng như Oliver đứng gần bưu điện ở đằng kia, vì nơi nào có vùng của nơi ấy, chẳng có gì nối chúng lại với nhau. Một dải thì là một mảnh vải liền cho mọi nơi. Hai cặp cùng nằm trong một dải thì gần nhau theo cùng một nghĩa, dù chúng ở đâu.

::: {.verse}
**Tấm bảng đem giặt**

| Nước xà phòng cuốn số đi,
| Dải màu ở lại, có gì nhạt đâu.
| Ai gần ai, hỏi không lâu:
| Chẳng cần số dặm, nhìn màu biết ngay.
| Nhà kia cũng giống nhà này,
| Cùng chung một dải, xưa nay công bằng.
:::

Để thấy các dải quả thật biết nhiều hơn, ta làm một tấm bảng thứ hai. Trong truyện đầu tiên có chiếc kính ngắm đặt bên con đường vô tận, và khoảng cách giữa hai ngôi nhà là góc giữa chúng. Cây thước ấy cho đúng các tập mở như ki-lô-mét. Giờ hãy xem những cặp nhà cách nhau $1$ ki-lô-mét.

| Từ nhà | tới nhà | trên đường | theo kính ngắm |
|---:|---:|---:|---:|
| 0 | 1 | 1 km | 45° |
| 1 | 2 | 1 km | 18,4° |
| 2 | 3 | 1 km | 8,1° |
| 5 | 6 | 1 km | 1,8° |
| 10 | 11 | 1 km | 0,52° |
| 100 | 101 | 1 km | 0,0057° |

Trên tấm bảng của kính ngắm, dải gồm mọi cặp cách nhau dưới $10$ độ hẹp ở quanh nhà $0$, rồi càng ra xa càng rộng. Bạn cho phép ít độ đến mấy thì ở tít ngoài xa vẫn có những nhà cách nhau một ki-lô-mét, thậm chí một nghìn ki-lô-mét, được tính là gần. Vậy không dải nào của kính ngắm nằm lọt trong dải $1$ ki-lô-mét. Hai tấm bảng có cùng các tập mở mà khác nhau về các dải.

![Hình 2. Hai tấm bảng của cùng một con đường. Bên trái là các cặp cách nhau dưới 1 ki-lô-mét, bên phải là các cặp cách nhau dưới 10 độ.](figs/02-vi.svg)

## Không còn con số thì theo luật nào?

Số đã trôi hết thì lấy gì để biết miếng vải tô màu này là bảng khoảng cách, chứ không phải khăn trải bàn? Giáo sư Abel hỏi vọng ra từ sau dây phơi. Alice lấy bút ghi lại những điều luôn đúng với các dải của một cây thước, rồi gạch bỏ chữ "thước". Trên giấy còn lại ba luật.

1. Đường chéo luôn có màu. Ai cũng ở gần chính mình.
2. Gấp tấm vải theo đường chéo thì mặt kia của mỗi dải cũng là một dải. Nếu $x$ gần $y$ thì $y$ gần $x$.
3. Dải nào cũng có một dải bằng một nửa của nó: đi liền hai bước trong dải hẹp thì vẫn chưa ra khỏi dải rộng.

Quan trọng nhất là luật thứ ba. Khi còn thước thì luật này dễ hiểu. Bước đầu chưa tới $\frac12$, bước sau cũng chưa tới $\frac12$, vậy đi cả hai bước vẫn chưa tới $1$, vì đường thẳng không bao giờ dài hơn đường vòng. Bỏ thước đi, điều ấy chỉ còn sót lại ở luật này.

![Hình 3. Luật thứ ba. Hai cặp (x; y) và (y; z) là hai bước trong dải hẹp. Khi đó cặp (x; z) nằm trong dải rộng. Bên phải là hai bước ấy trên đường.](figs/03-vi.svg)

Phải thêm hai luật nữa. Tập các cặp nào chứa trọn một dải cũng được coi là dải, và phần chung của hai dải cũng là một dải. Họ tập nào theo hai luật này và không có tập rỗng thì gọi là **bộ lọc**. Ở Chương 8 nó là cái rây. Chẳng hạn, hãy lấy mọi tập số nguyên chứa tất cả các số kể từ một số nào đó. Phần chung của "từ $10$ trở đi" và "từ $50$ trở đi" là "từ $50$ trở đi". Một bộ lọc gồm các tập cặp mà theo cả ba luật đầu thì gọi là **cấu trúc đều**, và xứ có một cấu trúc như thế là **không gian đều**. Mỗi tập trong bộ lọc ấy gọi là một **entourage**, từ tiếng Pháp chỉ những người vây quanh một ai đó.

Gọi là "dải" cho dễ hình dung, chứ entourage có thể có chỗ phình ra rất rộng. Tập mọi cặp có $|x-y|<1+|x|$ há ra như mõm cá sấu, nhưng theo luật thứ nhất trong hai luật thêm này, nó vẫn là một entourage của con đường, vì bên trong có dải $|x-y|<1$. Chỉ cần tìm thấy một dải nằm trong là đủ.

## Bốn ngôi nhà

Nếu chỉ có bốn ngôi nhà mang số $1;2;3;4$ thì các luật này có còn nghĩa gì không? Oliver tô một tấm bảng mười sáu ô. Theo cậu, hai nhà là gần nếu chúng sát vách nhau, hoặc là cùng một nhà. Làng nào mà chẳng thế.

Đường chéo có màu, và gấp bảng lại thì khớp. Nhưng bảng của Oliver không có dải nào bằng một nửa. Nhà $1$ gần nhà $2$, nhà $2$ gần nhà $3$, nên đi hai bước là tới nhà $3$, mà nhà $3$ lại không gần nhà $1$. Nếu đây là dải hẹp nhất ta có, luật thứ ba bị phạm. Ngoài đời ta vẫn sống như vậy và gọi đó là hàng xóm. Trong một không gian đều thì không được.

Alice tô một tấm khác. Cô xếp nhà $1$ và nhà $2$ vào một khu, nhà $3$ và nhà $4$ vào khu kia, rồi coi hai nhà là gần nếu chúng ở cùng khu. Đi hai bước hay một trăm bước cũng không ra khỏi khu. Dải này là một nửa của chính mình.

![Hình 4. Hai tấm bảng của bốn ngôi nhà. Bên trái, đi hai bước từ nhà 1 tới nhà 3, mà ô ấy không có màu. Bên phải, không ai ra khỏi khu của mình. Ở cả hai bảng, đường chéo tô đậm hơn.](figs/04-vi.svg)

| Tấm bảng của bốn nhà | 1 đường chéo | 2 gấp lại | 3 một nửa |
|---|---|---|---|
| sát vách | có | có | không |
| hai khu $\{1;2\}$ và $\{3;4\}$ | có | có | có |
| chỉ có đường chéo | có | có | có |
| cả mười sáu ô | có | có | có |

Khi số nhà hữu hạn thì không còn kiểu nào khác. Lúc ấy phần chung của mọi dải cũng là một dải, dải hẹp nhất, nên nó phải là một nửa của chính mình. Vậy nhà nào đi từng bước mà tới được thì vốn đã ở gần, và làng chia thành từng khu. Bốn ngôi nhà chia thành khu được theo $15$ cách, nên có $15$ cấu trúc đều. Con đường vô tận thì khác, ở đó dưới mỗi dải lại có một dải hẹp hơn, cứ thế mãi.

::: {.verse}
**Sát vách của sát vách**

| Nhà tôi sát nhà ông,
| Nhà ông sát nhà bà.
| Cứ sát thêm nghìn lượt,
| Ai ngờ tới biển xa!
|
| Muốn đi liền hai bước
| Mà vẫn ở gần nhau,
| Thì mỗi bước chỉ được
| Nửa dải rộng ban đầu.
:::

## Tấm bảng đã giặt làm được gì

Ông Baire đã nguôi nguôi. Ông kể ra ba việc mà xưa nay ông cứ tưởng phải có con số mới làm được. Hóa ra chỉ cần các dải.

Việc thứ nhất là một lời hứa có hiệu lực ở mọi nơi. Một cỗ máy biến $x$ thành $f(x)$ là liên tục nếu những nơi gần nhau được đưa tới những nơi gần nhau, nhưng gần bao nhiêu mới đủ thì mỗi nơi có thể một khác. Nó **liên tục đều** nếu một dải là đủ cho tất cả: với mỗi dải $V$ ở cửa ra, có một dải $U$ ở cửa vào sao cho mọi cặp trong $U$ đều được đưa tới một cặp trong $V$. Máy nhân đôi thuộc loại này. Máy $x^2$ trên con đường vô tận thì không, cứ xem một bước dài $0{,}1$ là thấy.

| Bước | từ 1 tới 1,1 | từ 10 tới 10,1 | từ 100 tới 100,1 |
|---|---:|---:|---:|
| qua máy $x^2$ thành | 0,21 | 2,01 | 20,01 |

Việc thứ hai là phép thử cho một chuyến đi. Trong một dãy Cauchy, kể từ một chặng nào đó, mọi chặng đều gần nhau. Ta gọi tập các chặng ấy là $A$. Mọi cặp gồm hai chặng của $A$ làm thành tập $A\times A$, và trên tấm bảng chúng nằm trong một hình vuông đặt trên đường chéo của bảng. Phép thử vì thế nói rằng: dải nào cũng chứa lọt một hình vuông như vậy, miễn là ta bỏ đi đủ nhiều chặng đầu. Nếu không có danh sách các chặng, ta lấy một bộ lọc. (Chuyến đi nào cũng cho một bộ lọc: mọi tập chứa tất cả các chặng kể từ một chặng nào đó.) Đó là **bộ lọc Cauchy** nếu với mỗi dải, bộ lọc có một tập $A$ mà $A\times A$ nằm lọt trong dải ấy.

![Hình 5. Phép thử cho một chuyến đi. Các chặng là 1/2, 3/4, 7/8 và cứ thế. Hình vuông của mọi chặng kể từ chặng thứ nhất không lọt vào dải các cặp cách nhau dưới 0,2, còn hình vuông của mọi chặng kể từ chặng thứ ba thì lọt.](figs/05-vi.svg)

Việc thứ ba là tính đầy đủ: bộ lọc Cauchy nào cũng tới được một nơi. Với các dải của một cây thước, điều này giống hệt như trước kia với các chuyến đi. Vậy ta sửa được câu đã nói trong truyện đầu tiên. Tính đầy đủ không thuộc về các tập mở, nhưng cũng không cần tới ki-lô-mét. Nó thuộc về các dải. Con đường của ki-lô-mét và con đường của kính ngắm có cùng các tập mở, mà chỉ con đường thứ nhất là đầy đủ.

| | Thước | Dải | Tập mở |
|---|---|---|---|
| Từ $x$ tới $y$ bao xa? | biết | không | không |
| Cặp $x,y$ ở đây và cặp $u,v$ đằng kia có gần theo cùng một nghĩa không? | biết | biết | không |
| Liên tục đều, Cauchy, đầy đủ | có | có | không |
| Liên tục, tới nơi, liên thông, compact | có | có | có |

Từ trái sang phải thì lúc nào cũng đi được. Thước cho ra các dải, các dải cho ra các tập mở. Bước thứ nhất làm mất các con số, bước thứ hai làm mất cách so những nơi xa nhau. Đừng trông mong có đường quay lại: con đường của ta chỉ có một họ tập mở, mà ta đã thấy hai họ dải khác nhau.

## Dải mà không cần đo

Có những xứ tự dưng mà có dải, chẳng ai phải đo gì. Xứ nào cộng và trừ được, và cả hai phép đều liên tục, thì gọi là một **nhóm tô pô**. Ở đó chỉ cần biết các vùng quanh số $0$. Lấy một vùng $V$ như thế và coi $x$ gần $y$ khi $y-x$ nằm trong $V$. Vậy là một vùng ở một nơi được mang đi khắp mọi nơi. Nhờ thế nhóm tô pô nào cũng có các dải và các bộ lọc Cauchy. Nó cũng có đầy đủ hóa: một xứ lớn hơn, có thêm chỗ cho mỗi bộ lọc Cauchy chưa tới được đâu.

Đầy đủ hóa ra xứ nào thì còn tùy các dải. Trong Vương quốc Phân số ta cộng và trừ được. Với các vùng quen thuộc quanh $0$, ta được các dải quen thuộc, và đầy đủ hóa thì được đường thẳng thực. Nhưng cũng vương quốc ấy còn có một tấm bảng khác. Hãy chọn số $5$ và bắt đầu với các số nguyên. Hai số là gần nếu hiệu của chúng chia hết cho $5$, gần hơn nữa nếu hiệu chia hết cho $25$, rồi cho $125$, và cứ thế. Trên tấm bảng này, $7$ và $132$ là hàng xóm thân, vì $132-7=125$, còn $7$ và $8$ là người lạ. Với các phân số, luật vẫn vậy. Ta coi $\frac{25}3$ là chia hết cho $25$, vì nó bằng $25$ nhân với $\frac13$, mà mẫu của $\frac13$ không có thừa số $5$.

![Hình 6. Tấm bảng của số 5, vẽ cho các nhà từ 0 tới 49. Màu cam là các cặp có hiệu chia hết cho 5, màu đen là các cặp có hiệu chia hết cho cả 25. Đường chéo vẫn còn đó, nhưng chẳng có gì trông giống một dải nữa.](figs/06-vi.svg)

Cả ba luật đều được giữ, và luật thứ ba chẳng tốn công gì: hai hiệu cùng chia hết cho $25$ thì tổng của chúng cũng vậy. Khoảng cách này chẳng còn dính dáng gì tới ki-lô-mét, vậy mà ta vẫn hỏi được chuyến đi nào tới nơi. Hãy xem chuyến này.

| Chặng $x$ | hiệu với chặng trước | $x^2+1$ |
|---:|---:|---|
| 2 | | $5$ |
| 7 | $5$ | $50=25\cdot2$ |
| 57 | $50=25\cdot2$ | $3250=125\cdot26$ |
| 182 | $125$ | $33\,125=625\cdot53$ |
| 2057 | $1875=625\cdot3$ | $4\,231\,250=3125\cdot1354$ |

Ta đi tiếp mãi được, mỗi hàng thêm ít nhất một thừa số $5$. (Vì sao lúc nào cũng có số tiếp theo thì phải chứng minh, và ta bỏ qua phần ấy.) Vậy đây là một dãy Cauchy theo tấm bảng của số $5$. Nơi nó tới phải là một ngôi nhà mà bình phương của địa chỉ bằng $-1$, và không phân số nào như thế. Lại một chỗ trống ở cuối một chuyến đi không chê vào đâu được. Đầy đủ hóa để lấp những chỗ trống này, ta được **các số 5-adic**. Đó là một xứ khác hẳn đường thẳng thực, dù được dựng từ cùng các phân số, theo cùng một cách. Chỉ có các dải là khác. Trong số học, những số này giúp ta biết một phương trình có nghiệm nguyên hay không.

## Những xứ nào có thể có dải?

Hãy coi một hàm liên tục là một bức tranh vẽ lên xứ ấy. Mỗi nơi nhận một sắc xám, từ $0$ là trắng tới $1$ là đen, và không chỗ nào đổi màu đột ngột. Nếu một xứ Hausdorff có cấu trúc đều thì ở đó có rất nhiều tranh: với mỗi tập đóng và mỗi nơi nằm ngoài nó, có một bức để trắng nơi ấy và tô đen cả tập đóng. Những xứ như thế gọi là **hoàn toàn chính quy**. Chiều ngược lại cũng đúng. Khi có đủ tranh, mỗi bức tranh $f$ cho ta các dải gồm mọi cặp có $|f(x)-f(y)|<\varepsilon$, và những dải ấy cùng các phần chung của chúng trả lại đúng các tập mở. Chiều thứ nhất có chứng minh dài hơn, và ta bỏ qua.

Lại có những xứ có dải mà không ai làm nổi một cây thước cho hợp. Lấy mỗi số thực một công tắc đèn. Một điểm của xứ này cho biết từng công tắc đang bật hay tắt. Mỗi danh sách hữu hạn các công tắc cho một dải: mọi cặp điểm giống nhau ở các công tắc trong danh sách ấy.

Giả sử có cây thước cho đúng các tập mở ấy. Hãy nhìn điểm mà mọi công tắc đều tắt, và vùng gồm các điểm cách nó dưới $1$, rồi dưới $\frac12$, dưới $\frac13$, và cứ thế. Vùng nào cũng mở, nên có một danh sách hữu hạn mà hễ tắt hết các công tắc trong đó thì ở trong vùng. Ta nối các danh sách ấy lại, cái này sau cái kia. Chúng thành một danh sách dài, mà không danh sách nào chứa hết mọi số thực, nên có một công tắc không nằm trong danh sách nào cả. Bạn hãy bật riêng công tắc ấy. Điểm mới nằm trong mọi vùng. Khoảng cách từ nó tới điểm đầu nhỏ hơn mọi $\frac1n$, tức là bằng $0$, dù đó là hai điểm khác nhau. Thước nào mà lại thế được! Xứ này được viết là $\{0;1\}^{\mathbb R}$, nghĩa là với mỗi số thực ta chọn $0$ hoặc $1$.

![Hình 7. Các công tắc. Mỗi vùng có một danh sách hữu hạn, và ai tắt hết các công tắc trong danh sách thì ở trong vùng. Gộp mọi danh sách lại vẫn sót một công tắc. Điểm chỉ bật riêng công tắc này nằm trong mọi vùng.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ thước tới dải, rồi từ dải tới tập mở. Những từ trong ô giữa là các từ của chương này, và chúng không cần tới con số.](figs/08-vi.svg)

Ông Baire gấp tấm bảng theo đường chéo, chỗ mà luật thứ hai làm cho hai nửa khớp nhau, rồi cất vào chiếc túi đã sạch. Với các dải thông thường, các phân số giờ đã có đường thẳng thực của mình, và trên đó, ở $1{,}41421\ldots$, có một ngôi nhà sáng đèn bên cửa sổ. Ông tới uống trà trễ mười một năm. Ông gõ cửa, cửa mở, và ông ghi hàng thứ hai vào cuốn sổ *Đã tới*. Oliver thì vẫn nghĩ tới cái chậu giặt. Nếu giặt được các con số ra khỏi một tấm bảng, thì còn những gì của chương này làm được ngay trên bàn bếp, với giấy, kéo và một mẩu dây?

## Bí mật toán học

> **Cấu trúc đều:** một bộ lọc $\mathcal U$ trên tập $X\times X$ sao cho
>
> 1. mỗi $U\in\mathcal U$ đều chứa đường chéo $\Delta=\{(x;x):x\in X\}$,
> 2. nếu $U\in\mathcal U$ thì $U^{-1}=\{(y;x):(x;y)\in U\}\in\mathcal U$,
> 3. với mỗi $U\in\mathcal U$ có một $V\in\mathcal U$ mà $V\circ V\subseteq U$.
>
> **Tập mở:** $N$ là một lân cận của $x$ nếu nó chứa một tập $U[x]=\{y:(x;y)\in U\}$ với $U\in\mathcal U$.
>
> **Từ một metric:** mọi tập chứa một trong các tập $U_\varepsilon=\{(x;y):d(x,y)<\varepsilon\}$ với $\varepsilon>0$. **Từ một nhóm tô pô:** mọi tập chứa một trong các tập $\{(x;y):x^{-1}y\in V\}$ với $V$ là một lân cận của phần tử trung hòa.
>
> **Bộ lọc Cauchy:** một bộ lọc $\mathcal F$ trên $X$ sao cho với mỗi $U\in\mathcal U$ có một $A\in\mathcal F$ mà $A\times A\subseteq U$. $X$ là **đầy đủ** nếu mọi bộ lọc Cauchy đều hội tụ. Với không gian metric, điều này trùng với tính đầy đủ theo các dãy.
>
> **Định lý.** Tô pô của một không gian Hausdorff sinh ra từ một cấu trúc đều khi và chỉ khi không gian ấy hoàn toàn chính quy.

Cách đọc các ký hiệu: $X\times X$ là tập mọi cặp, $\Delta$ là chữ delta, chỉ đường chéo, còn $U^{-1}$ là $U$ gấp qua đường chéo. $V\circ V$ là tập mọi cặp $(x;z)$ mà có một $y$ với $(x;y)\in V$ và $(y;z)\in V$, tức là đi hai bước của $V$. Phần tử trung hòa của một nhóm là phần tử không làm thay đổi gì. Trong một nhóm viết bằng dấu $+$, đó là $0$, còn $x^{-1}y$ chính là $y-x$. Một bộ lọc trên $X\times X$ là một họ các tập gồm các cặp, không có tập rỗng, và hễ có một tập thì có mọi tập lớn hơn, hễ có hai tập thì có phần chung của chúng.

Nếu phần chung của mọi entourage chỉ là đường chéo thì hai nơi bất kỳ phân biệt được với nhau, và không gian là Hausdorff. Hai khu nhà của Alice là một ví dụ mà điều này không đúng.

## Sổ tay của Alice

| Ý | Hình để nhớ | Dùng để làm gì |
|---|---|---|
| Entourage | Dải dọc theo đường chéo của tấm bảng | Gần theo cùng một nghĩa ở mọi nơi |
| Ba luật | Đường chéo, gấp lại, một nửa | Nói tới gần nhau mà không cần con số |
| Lát cắt $U[x]$ | Từ $x$ đi lên và nhìn màu | Lấy lại các tập mở |
| Liên tục đều | Một dải cho cả con đường | Lời hứa có hiệu lực ở mọi nơi |
| Bộ lọc Cauchy | Hình vuông lọt trong dải | Thử các chuyến đi mà không có thước |
| Đầy đủ hóa | Hai tấm bảng của các phân số | Số thực và số 5-adic |
| Hoàn toàn chính quy | Có đủ tranh | Đúng là những xứ có thể có dải |

## Thử nghĩ xem

1. Trong làng có năm ngôi nhà xếp thành một hàng. Hai nhà là gần nếu giữa chúng có nhiều nhất một nhà. Nếu đây là dải hẹp nhất thì luật nào trong ba luật bị phạm?
2. Trên tấm bảng của số $5$, trong các số $1;27;52;627$, số nào gần $2$ nhất?
3. Cỗ máy $f(x)=\frac1x$ chạy trên con đường từ $0$ tới $1$, không kể hai đầu. Với mỗi dải ở cửa vào, dù hẹp đến đâu, hãy tìm trong dải ấy hai nơi mà kết quả cách nhau hơn $1$.

::: {.answers}
**Lời giải.** 1. Luật thứ ba. Từ nhà $1$ tới nhà $3$ rồi từ nhà $3$ tới nhà $5$ là hai bước, mà giữa nhà $1$ và nhà $5$ có tới ba nhà. Hai luật đầu vẫn được giữ. 2. Các hiệu là $-1$; $25$; $50$ và $625$. Số cuối chia được cho $5$ bốn lần, nên $627$ gần nhất. $27$ và $52$ gần $2$ ngang nhau, cùng ở mức $25$, còn $1$ là người lạ. 3. Lấy $\frac1n$ và $\frac1{n+2}$. Kết quả là $n$ và $n+2$, cách nhau $2$. Còn hai nơi ấy cách nhau chưa tới $\frac1n$, nên khi $n$ đủ lớn, chúng nằm lọt trong dải. Vậy trên con đường này $\frac1x$ liên tục mà không liên tục đều.
:::

## Ghi chú lịch sử

**Đều mà không cần khoảng cách.** Các dải dọc theo đường chéo có từ một cuốn sách André Weil xuất bản năm 1937. Tên sách đã nói đủ cả hai điều: "Về các không gian có cấu trúc đều và về tô pô đại cương". Hai năm sau, J. H. C. Whitehead viết bài giới thiệu cuốn sách. Theo ông, sách muốn nói về liên tục đều và hội tụ đều mà không cần đến khoảng cách. Ông viết thêm rằng bắt một tô pô phải sinh ra từ một metric là một điều hạn chế. Weil thuộc nhóm người cùng ký tên Nicolas Bourbaki trên các cuốn sách của mình. Một thành viên khác, Henri Cartan, về sau kể lại cách họ dựng số thực từ các phân số: đó là một trường hợp của việc đầy đủ hóa một nhóm tô pô, và việc này lại dựa trên việc đầy đủ hóa một không gian đều. Vậy ở đây đường thẳng thực cũng được dựng bằng các dải.

*Nguồn: MacTutor History of Mathematics, "André Weil's books" (có bài của J. H. C. Whitehead) và "Bourbaki: the pre-war years".*

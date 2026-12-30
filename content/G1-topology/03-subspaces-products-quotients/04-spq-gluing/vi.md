---
title: Người thợ may dán các đường biên
form: 2
quote: "Phải, đây là cột số 0. Bạn cháu cũng đang ở cột số 0. Không, không phải ở đây."
by: "Ông chủ quán xanh"
---

Súp đã nguội hẳn khi ông Möbius hỏi có ai còn cần hai cái bát không. Kim thì ông đã xâu chỉ xong rồi, nên chẳng ai nỡ bảo là còn.

Hai cái bát, một trắng một xanh. Ông úp bát xanh lên bát trắng, miệng kề miệng, y như giáo sư Abel đã làm. Cả ngày hôm ấy ông chỉ dán một tờ giấy với chính nó, và việc ấy đã có luật: một tập là mở trong thế giới mới khi những gì làm nên tập ấy mở trên tờ giấy. Nhưng bây giờ biết nhìn lên tờ giấy nào? Trước mặt là hai cái bát. Muốn may hai thế giới vào nhau thì trước đó chúng phải là một thế giới đã. Oliver nhận xét rằng hai cái bát này đứng chung một bàn suốt cả tối mà có thành một đâu.

## Để cạnh nhau

Hóa ra chẳng khó mấy. Lấy tất cả các điểm của cả hai bát, chưa khâu gì hết. Giờ chỉ còn thiếu danh sách các tập mở, tức là những vùng mà ai ở trong cũng còn chút chỗ trống quanh mình. Con kiến trong bát trắng tìm chỗ trống ngay trong bát trắng. Bên bát xanh có chuyện gì, kiến không cần biết. Vậy một tập là mở khi phần nằm trong bát trắng mở trong bát trắng và phần nằm trong bát xanh mở trong bát xanh. Thế giới có danh sách ấy gọi là **hợp rời** của $X$ và $Y$, viết là $X\sqcup Y$.

![Hình 1. Hai cái bát để cạnh nhau là một thế giới. Tập mở này có một phần trong mỗi bát, phần nào cũng mở trong bát của mình.](figs/01-vi.svg)

Hai bát phải cách nhau bao xa? Luật không hỏi chuyện ấy. Ở giữa có thể là một mẩu bánh mì, cũng có thể là cả một vùng biển. "Để cạnh nhau" chỉ là cách ta vẽ ra cho dễ thấy.

Với những thế giới nhỏ, ta viết được trọn danh sách. Thế giới nhỏ trong tiệm kem có hai điểm $a$, $b$ và ba tập mở: tập rỗng, một mình $a$, và cả hai. Lấy một bản màu trắng, rồi một bản màu xanh với hai điểm tên là $a'$ và $b'$. Mỗi tập mở bên trắng ghép được với mọi tập mở bên xanh.

| Phần trắng, phần xanh | rỗng | $a'$ | $a',b'$ |
|---|---|---|---|
| **rỗng** | rỗng | $a'$ | $a',b'$ |
| **$a$** | $a$ | $a,a'$ | $a,a',b'$ |
| **$a,b$** | $a,b$ | $a,b,a'$ | $a,b,a',b'$ |

Hai điểm với hai điểm là bốn, còn ba tập mở với ba tập mở thì ra chín. Hãy nhìn góc dưới bên trái của bảng. Cả bản màu trắng là một tập mở, và cả bản màu xanh cũng thế. Bỏ đi một tập mở thì phần còn lại là tập đóng. Thế là bản màu trắng vừa mở vừa đóng. Cửa thì không thể vừa mở vừa đóng, còn tập hợp thì được. Ở đây điều đó chỉ có nghĩa là không con kiến nào trên miệng bát trắng phải tựa vào bát xanh.

## Miệng kề miệng

Giờ thì kim bắt đầu làm việc được. Mỗi điểm trên miệng bát xanh được khâu vào đúng điểm trên miệng bát trắng nằm ngay dưới. Luật của không gian thương cần một thế giới để nhìn vào, và ta đã có: hai cái bát để cạnh nhau. Nửa cái ao trong bát trắng và nửa cái ao trong bát xanh, cạnh thẳng nằm ở cùng một quãng miệng bát, ghép thành một cái ao tròn ngay trên đường nối. Con kiến bơi ngang qua, dò hết danh sách các tập mở, chẳng thấy dấu kim nào.

![Hình 2. Điểm khớp điểm, miệng kề miệng. Hai nửa ao gặp nhau ở đường nối, và hai cái bát thành một mặt cầu.](figs/02-vi.svg)

Thế giới mới là mặt cầu $S^2$, lớp vỏ của quả bóng. (Số 2 nhỏ cho biết đây là một mặt.) Để biết chắc không có gì hỏng, hãy ép phẳng cả hai bát. Mỗi bát thành một miếng vải tròn, mỗi điểm của vải có một vị trí $(x;y)$ với $x^2+y^2\le1$. Điểm của miếng xanh ở vị trí $(x;y)$ được đưa lên độ cao $\sqrt{1-x^2-y^2}$, điểm của miếng trắng ở cùng vị trí được đưa xuống $-\sqrt{1-x^2-y^2}$. Ở vị trí $(0{,}6;0)$, hai độ cao là $0{,}8$ và $-0{,}8$: hai điểm của mặt cầu, điểm này ngay trên điểm kia.

![Hình 3. Mặt cầu bổ dọc. Ở vị trí 0,6, miếng xanh lên đến 0,8 và miếng trắng xuống đến −0,8. Trên mép, cả hai độ cao đều bằng 0.](figs/03-vi.svg)

Trên mép thì $x^2+y^2=1$, căn bậc hai bằng 0. Vậy hai miếng vải đưa hai điểm đã khâu với nhau về cùng một chỗ, giống như bản đồ thời tiết chỉ ghi cho viên hải quan một nhiệt độ. Một ánh xạ như thế chuyển được xuống thế giới đã khâu. Ở đó ánh xạ liên tục, phủ hết mặt cầu, và ngoài các cặp đã khâu thì không có hai điểm nào trùng nhau. Chiều về cũng liên tục. Chỗ này ta lại mượn của chương các không gian compact, vì mỗi miếng vải còn đủ cả mép.

## Đường nối là một ánh xạ

Ông Möbius nhìn quanh xem còn gì để khâu, và thấy ngay lỗ thủng trên tay áo Oliver. Miếng vá tròn thì có mép. Nhưng tay áo là một tấm vải khác, và mép miếng vá đặt vào đâu trên đó cũng được. Trước mũi kim đầu tiên, người thợ may phải biết điều gì? Với mỗi điểm trên mép miếng vá, ông phải biết điểm ấy nằm lên điểm nào của tay áo. Đó là một ánh xạ.

Gọi $A$ là phần của $X$ được khâu, và cho $f:A\to Y$ là một ánh xạ liên tục. Để $X$ và $Y$ cạnh nhau, rồi dán mỗi điểm $a$ của $A$ vào điểm $f(a)$. Thế giới mới viết là $X\cup_fY$. Lấy hai chiếc vòng làm ví dụ. Cho $X$ là chiếc vòng thứ nhất, $A$ là đúng một điểm của vòng ấy, còn $f$ đưa điểm ấy đến một điểm của chiếc vòng thứ hai $Y$. Khâu một mũi, và $X\cup_fY$ là hình số tám. Đường nối chính là ánh xạ $f$, và không ai bắt $f$ phải đưa hai điểm khác nhau đến hai chỗ khác nhau. Mép vải có thể chụm cả về một điểm, cũng có thể quấn hai vòng quanh một chiếc vòng.

| Thứ đem khâu | Phần $A$ | $f$ đưa đến đâu | Thế giới mới |
|---|---|---|---|
| miếng vải tròn | mép vải | mép của miếng vải thứ hai, điểm khớp điểm | mặt cầu |
| chiếc vòng | một điểm | một điểm của chiếc vòng thứ hai | hình số tám |
| miếng vải tròn | mép vải | tất cả về một điểm duy nhất | cái túi rút chặt miệng, lại là mặt cầu |
| miếng vải tròn | mép vải | quấn hai vòng quanh chiếc vòng | mặt phẳng xạ ảnh |
| dải Möbius | mép duy nhất của dải | mép của dải Möbius thứ hai | chai Klein |

Hai không gian nối với nhau ở đúng một điểm gọi là **tổng chêm**, và hình số tám là tổng chêm $S^1\vee S^1$. Dòng thứ ba là sợi dây rút trong truyện trước. Dòng thứ tư là mặt phẳng xạ ảnh, cũng đã gặp ở đó: mép vải quấn hai vòng thì đi được nửa mép đã về lại chỗ đầu, nên mỗi điểm trên mép gặp đúng điểm đối diện. Đọc đến dòng thứ năm, Oliver lặng người. Cậu đã dùng hết cả một tờ giấy vì cái chai ấy, mà hóa ra hai dải giấy là đủ. Câu đố 3 cho thấy vì sao.

![Hình 4. Bốn dòng cuối của bảng. Phần màu xanh được khâu, mũi tên chỉ chỗ đặt đến. Ở góc dưới bên trái, hai điểm đối diện trên mép về cùng một điểm của chiếc vòng.](figs/04-vi.svg)

Còn một kiểu nữa mà thợ may nào cũng thuộc. Dựng đứng một sợi dây rồi đặt ở mỗi độ cao một chiếc vòng. Ta được cái ống, tức là tích của chiếc vòng với sợi dây. Luồn dây vào mép trên rồi rút cho cả mép thành một điểm. Ta được chiếc mũ sinh nhật. Thay chiếc vòng bằng một không gian $X$ bất kỳ cũng được: ở mỗi độ cao đặt một bản của $X$, rồi rút cả bản trên cùng về một điểm. Kết quả gọi là **nón** $CX$. Lấy tay ấn bẹp chiếc mũ xuống: lại là miếng vải tròn, chóp mũ nằm ở giữa. Nếu rút luôn cả mép dưới thì ta được cái đèn lồng, mà đèn lồng thì lại là mặt cầu.

![Hình 5. Cái ống, chiếc mũ và cái đèn lồng. Mép trên thành một điểm, rồi mép dưới cũng thành một điểm.](figs/05-vi.svg)

## Hai quán trọ ở cột số 0

Ông Möbius có hai bản của tấm bản đồ vẽ con đường nhà vua. Con đường ấy chạy thẳng qua xứ Topolia, mỗi con số có một cột cây số. Ông khâu bản này lên bản kia, cột nào khớp cột nấy. Đáng lẽ ta lại có đúng con đường cũ. Nhưng ở cột số 0, bản đồ nào cũng vẽ một quán trọ, một quán xanh, một quán cam, và ông không nỡ đâm kim qua quán trọ. Thế là ông khâu hết mọi chỗ, trừ hai điểm 0.

![Hình 6. Ở trên là hai bản của con đường, khâu với nhau ở mọi điểm trừ điểm 0. Ở dưới là con đường mới, có hai quán trọ ở cột số 0.](figs/06-vi.svg)

Hai bạn muốn đi thử con đường mới, bèn hẹn gặp nhau lúc ba giờ ở cột số 0. Cả hai đều đúng giờ. Alice ngồi bên cửa sổ quán xanh, Oliver ngồi bên cửa sổ quán cam. Bốn giờ, có ông bán phô mai bưng khay đi tới. Alice thấy ông ở cột số 1, rồi ở $0{,}1$, rồi ở $0{,}01$, coi như sát cửa. Sau đó cô thấy lưng ông ở cột $-0{,}01$, trên khay vơi một miếng phô mai. Miếng ấy Oliver đã mua.

::: {.verse}
**Ba giờ, cột số không**

| Ba giờ, cột số không,
| Hẹn rồi, chẳng sai đâu.
| Cô ngồi trong quán xanh,
| Cậu quán cam, ngóng lâu.
|
| Ông bán phô mai tới,
| Vừa sát cửa đây thôi,
| Chớp mắt cô nhìn lại,
| Lưng ông đã xa rồi.
|
| Bốn giờ, rồi năm giờ,
| Phô mai cắt hai khoanh.
| Chờ mãi không thấy bạn,
| Cậu chén hết sạch sanh.
|
| Sáu giờ, khép hai cửa,
| Ra đường liền gặp nhau:
| Quán tuy hai cửa đấy,
| Đường nào có hai đâu!
:::

"Nãy giờ cậu ở đâu?" Alice hỏi. "Ở cột số 0," Oliver đáp, "từ lúc ba giờ." Cả hai đều nói thật. Hai người đã ngồi ở hai điểm khác nhau. Sao cứ ngỡ là một chỗ? Hãy xem quanh mỗi quán có gì. Một lân cận của quán xanh gồm quán ấy và một quãng đường ở cả hai phía, ngắn bao nhiêu cũng được. Quán cam cũng thế. Có điều đường thì chỉ có một.

| Quãng đường của Alice dài đến | Của Oliver dài đến | Phần đường cả hai cùng có |
|---:|---:|---|
| $1$ | $1$ | từ $-1$ đến $1$, không kể hai quán |
| $0{,}1$ | $1$ | từ $-0{,}1$ đến $0{,}1$, không kể hai quán |
| $0{,}1$ | $0{,}01$ | từ $-0{,}01$ đến $0{,}01$, không kể hai quán |

Hai bạn lấy quãng đường ngắn đến đâu thì quãng ngắn hơn vẫn nằm trong cả hai. Trên đường thẳng bình thường không có chuyện ấy. Giữa hai cột cây số khác nhau luôn có cột thứ ba, nên ta cho mỗi cột một quãng đường dừng lại trước cột thứ ba là xong. Ở đây thì không có hai lân cận nào tách được hai quán. Một người khách nghỉ chân lần lượt ở các cột $1,\frac12,\frac13,\frac14$ và cứ thế mãi thì đi đến quán xanh, mà cũng đi đến quán cam, vì lân cận nào của quán nào cũng chứa mọi chỗ nghỉ về sau của người ấy. Một chuyến đi mà có hai nơi đến.

![Hình 7. Hai khung cửa sổ. Quãng đường xanh và quãng đường cam có chung phần sẫm, dù ngắn đến đâu.](figs/07-vi.svg)

Ngồi trong một quán thì không nhận ra điều gì lạ. Quán xanh cùng cả con đường là một bản sao đúng của đường thẳng, và quán cam cũng vậy. Quanh mỗi điểm, thế giới này bình thường, và nó được khâu từ hai đường thẳng bình thường.

Hãy nhìn phần $A$ của đường khâu này. Con đường bỏ đi cột số 0 không phải là tập đóng: đường đến gần 0 bao nhiêu cũng được mà 0 thì không thuộc về đường. Thợ may sẽ bảo là quên khâu mép. Vì thế trong $X\cup_fY$ phần $A$ phải đóng, như mép của miếng vải, hay như một điểm của chiếc vòng. Tập $A$ đóng không hứa được mọi thứ, vì bản thân $X$ hay $Y$ có thể đã là thế giới kỳ quặc rồi. Nhưng $A$ đóng thì hứa được rằng cả hai không bị méo: $Y$ thành một phần đóng của thế giới mới, phần còn lại của $X$ thì mở trong thế giới mới, và bên nào cũng giữ nguyên các tập mở vốn có. Điều này ta chỉ nêu ra, không chứng minh.

## Con đường đã đi

![Hình 8. Từ hai cái bát đến hai quán trọ.](figs/08-vi.svg)

Trước khi may hai thế giới vào nhau thì phải nhìn vào đâu? Nhìn vào cả hai, để cạnh nhau. Tối ấy ông Möbius vá xong lỗ thủng trên tay áo, vừa vá vừa hát thay lời cây kim:

::: {.verse}
**Lời cây kim**

| Lên rồi lại xuống mũi kim,
| Kiến đi qua mép khó tìm đường khâu.
| Muốn khâu đâu, cứ bảo nhau,
| Quấn hai vòng, hoặc chụm đầu một nơi.
| Có điều xin dặn một lời:
| Khâu thì khâu hết, chớ rời mép ra.
| Sót đi một điểm thôi mà,
| Thành hai quán trọ, thế là lạc nhau!
:::

Vừa lúc ấy đồng hồ của ông chết máy. Ông lắc lắc, áp vào tai nghe. Mai phải ra tiệm đồng hồ thôi, ông bảo. Trong tủ kính ở đó có một bánh xe bằng đồng, xoay đi một chút mà trông vẫn y như cũ. Lên cầu thang rồi, Alice còn nghĩ mãi. Nếu xoay xong mà bánh xe trông vẫn như cũ thì cái xoay ấy có làm được việc gì không?

## Bí mật toán học

> **Hợp rời:** $X\sqcup Y$ gồm một bản của $X$ và một bản của $Y$, không có điểm chung. Tập $W$ mở khi và chỉ khi $W\cap X$ mở trong $X$ và $W\cap Y$ mở trong $Y$. Ánh xạ đi từ $X\sqcup Y$ liên tục khi và chỉ khi nó liên tục trên $X$ và trên $Y$.
>
> **Không gian dán:** cho $A\subseteq X$ là tập đóng và $f:A\to Y$ liên tục. $X\cup_fY$ là không gian thương của $X\sqcup Y$ trong đó mỗi $a\in A$ được dán vào $f(a)$.
>
> **Tổng chêm:** $X\vee Y$ là không gian thương của $X\sqcup Y$ trong đó một điểm chọn trước $x_0$ của $X$ được dán vào một điểm chọn trước $y_0$ của $Y$, ngoài ra không dán gì.
>
> **Nón:** $CX=(X\times[0;1])/(X\times\{1\})$. Nón của đường tròn là đĩa tròn.
>
> **Đường thẳng có hai gốc:** hai bản của $\mathbb R$, dán với nhau tại mọi $x\ne0$. Điểm nào cũng có một lân cận là bản sao của $\mathbb R$. Mọi lân cận của gốc này đều gặp mọi lân cận của gốc kia, và các điểm $\frac1n$ đi đến cả hai gốc.

Cách đọc các ký hiệu: $\sqcup$ là phép hợp trong đó hai phần được giữ riêng, dù chúng làm từ cùng những điểm. $X\cup_fY$ đọc là "X dán vào Y theo f". Một điểm của thế giới mới hoặc là một điểm $y$ của $Y$ cùng với mọi điểm của $A$ mà $f$ đưa đến $y$, hoặc là một điểm của $X$ không thuộc $A$. Nếu $Y$ chỉ có một điểm thì cả $A$ thành một điểm, và ta gặp lại phép thu gọn $X/A$.

Chiếc mũ được ấn bẹp bằng ánh xạ $(p;t)\mapsto(1-t)\,p$, với $p$ là điểm trên vòng và $t$ là độ cao từ 0 đến 1. Ở độ cao 0 ta được chính chiếc vòng, ở độ cao 1 thì $p$ nào cũng cho điểm giữa. Chỉ các điểm của mép trên trùng nhau, đúng những điểm mà sợi dây rút đã chụm lại. Cái đèn lồng gọi là **không gian treo** của chiếc vòng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hợp rời $X\sqcup Y$ | Hai cái bát và mẩu bánh mì | Biến hai thế giới thành một trước khi khâu |
| Khâu miệng kề miệng | Mỗi bát nửa cái ao | Dựng mặt cầu từ hai đĩa tròn |
| Không gian dán $X\cup_fY$ | Miếng vá trên tay áo | Dùng ánh xạ để nói mỗi điểm của đường nối đặt vào đâu |
| Tổng chêm | Hình số tám | Nối hai không gian ở một điểm |
| Nón | Chiếc mũ sinh nhật | Chụm mọi điểm của một không gian về một điểm mới |
| Đường thẳng có hai gốc | Hai quán trọ, một con đường | Nhớ rằng dán những không gian tử tế vẫn có thể ra một không gian kỳ quặc |
| $A$ là tập đóng | Khâu cả mép | Giữ cho hai phần vẫn như cũ |

## Thử nghĩ xem

1. Lấy hai sợi dây, mỗi sợi là một bản của $[0;1]$. Khâu một đầu của sợi này vào một đầu của sợi kia thì được gì? Còn khâu điểm giữa của sợi này vào điểm giữa của sợi kia thì được gì?
2. Trong thế giới có hai quán trọ, một mình quán xanh có phải là tập đóng không?
3. Trải tờ giấy của chai Klein trong truyện trước ra: hai mũi tên ở cạnh trên và cạnh dưới cùng hướng, hai mũi tên ở cạnh trái và cạnh phải ngược hướng. Cắt theo hai đường nằm ngang, ở một phần tư và ba phần tư chiều cao. Từ cái chai đã dán, hai mảnh nào rơi ra?

::: {.answers}
**Lời giải.** 1. Đầu nối đầu thì được một sợi dây dài hơn, là bản sao của $[-1;1]$. Giữa nối giữa thì được hình chữ thập có bốn nhánh. Đó không phải là sợi dây, vì ở gần điểm khâu có bốn ngả để đi. 2. Phải. Muốn vậy thì phần còn lại, gồm con đường và quán cam, phải mở. Quán cam có quãng đường ở cả hai phía mà không chứa quán xanh, và mỗi điểm trên đường cũng thế. 3. Hai dải Möbius. Băng ở giữa có hai đầu trái và phải dán với mũi tên ngược nhau. Băng trên và băng dưới dính liền nhau qua cạnh trên và cạnh dưới, và hai đầu của băng rộng ấy cũng dán với mũi tên ngược nhau. Hai nhát cắt chính là đường khâu ở dòng thứ năm trong bảng.
:::

## Ghi chú lịch sử

**Cái chai trên bệ cửa sổ.** Klein mô tả cái chai của mình vào năm 1882. Theo lời Klein mà Konrad Polthier dẫn lại, ta lộn một đoạn ống cao su rồi cho ống đi xuyên qua chính nó, "sao cho mặt ngoài và mặt trong gặp nhau". Hồi còn đi học, Polthier được một người bạn chuyên làm dụng cụ thủy tinh cho giờ vật lý tặng cho một cái chai Klein thật. Ông đổ nước pha đỏ vào đến nửa chai để làm nhiệt kế. Gặp một đêm mùa đông, không khí trong chai co lại, hút thêm không khí bên ngoài vào. Sáng ra trời ấm lên, nước đỏ trào đầy bệ cửa sổ. Trong chai Klein bằng thủy tinh, không có vách nào ngăn trong với ngoài, và nước đã tìm được lối ra.

*Nguồn: Konrad Polthier, "Imaging maths: Inside the Klein bottle", Plus Magazine, ngày 1 tháng 9 năm 2003.*

**Cái tên hai chữ cái.** Năm 1949, Henry Whitehead đặt tên cho những không gian được dựng lên từng mảnh một: phức CW. Hai chữ cái ấy là hai điều kiện, tiếng Anh gọi là "closure finiteness" (bao đóng hữu hạn) và "weak topology" (tô pô yếu). Ông là người thích bàn toán trong lúc đi dạo. Khi được thừa kế đàn bò của mẹ, ông cùng vợ mua một trang trại ở phía bắc Oxford, và khách đến chơi thường đi quanh trang trại với ông cùng một con chó không mấy khi vâng lời. Chữ C đòi mỗi mảnh, kể cả mép, chỉ gặp hữu hạn mảnh khác. Chữ W thì ta đã quen: một tập là mở trong toàn thể khi phần của tập ấy trong từng mảnh, kể cả mép, là mở ở đó, như với hai cái bát.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", chữ C, và "Henry Whitehead", MacTutor History of Mathematics.*

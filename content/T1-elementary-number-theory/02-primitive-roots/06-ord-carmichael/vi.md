---
title: Một hồi chuông kết thúc điệu nhảy
form: 2
quote: "Tôi chỉ rung một lần. Ai đói trước lúc ấy là tại đeo nhầm số."
by: "Bà bếp, trên tấm bìa đặt cạnh chuông"
---

Bốn mươi tám bát súp đã bày trên chiếc bàn dài, còn bà bếp cầm chuông đứng bên cạnh mà không biết lúc nào thì rung.

Ngoài sân, bốn mươi tám em nhỏ đang nhảy trên mặt số 65 phiến đá, mỗi em ứng với một phần tử khả nghịch. Luật nhảy vẫn như mọi khi: xuất phát từ phiến 1, mỗi nhịp nhân với số trên lưng, trọn vòng 65 thì bỏ đi. Phiến 1 là nhà. Số nhịp cho đến khi một em về nhà lần đầu gọi là **cấp** của em ấy, và từ đó, cứ đến bội của cấp là em lại ở nhà. Phải rung chuông vào nhịp mà cả bốn mươi tám em cùng ở nhà.

Oliver được cử ra xem, thấy đúng lúc thì báo. Đến nhịp 4, cậu thấy trên phiến 1 đông nghịt, liền rung chuông. Mười sáu em chạy vào và ăn hết sạch bốn mươi tám bát.

::: {.verse}
**Hồi chuông ở nhịp Tư**

| Nhịp Tư vừa điểm, chuông rung,
| Vù vù mười sáu đứa cùng vào ăn.
| Súp ngon chẳng đợi người thân,
| Bốn mươi tám bát hết dần, sạch veo.
| Những em về muộn đói meo
| Nhìn trong đáy bát, ngó theo cái nồi.
| Bà im lặng, đứng một hồi,
| Cầm chuông rồi bảo: "Cậu ngồi rửa đi."
:::

Trong lúc chờ nấu nồi súp khác, cậu viện một định lý ra để bào chữa. Ở chương 1, ta đã thấy rằng đến nhịp $\varphi(n)$ thì mọi phần tử khả nghịch đều ở nhà, mà $\varphi(65)=48$. Cậu bảo, lẽ ra cứ đợi đến nhịp 48 là chắc chắn không sai. Đúng thế thật. Nhưng bà bếp hỏi: có nhất thiết phải đợi lâu đến vậy không? Để bốn mươi tám nhịp thì súp nào còn ngon.

## Nhịp nào có ai ở nhà

Alice đi hỏi từng em và ghi lại cấp của các em.

| Cấp | 1 | 2 | 3 | 4 | 6 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| Số em | 1 | 3 | 2 | 12 | 6 | 24 |

Không em nào cần quá mười hai nhịp, và cả sáu cấp ấy đều là ước của 12. Vì thế, đến nhịp 12 thì tất cả các em cùng ở nhà, có em đã là lần thứ hai, có em là lần thứ sáu.

![Hình 1. Mỗi cấp một dòng. Chấm đặc nghĩa là các em ấy đang ở nhà. Ở nhịp 12 cả cột đều đặc, đến nhịp 24 lại như thế.](figs/01-vi.svg)

Nhịp đầu tiên mà mọi phần tử khả nghịch cùng ở nhà có tên riêng. Nó gọi là **hàm Carmichael**, viết là $\lambda_C(n)$, với chữ Hy Lạp lambda và chữ C của tên Carmichael. Vậy $\lambda_C(65)=12$, còn $\varphi(65)=48$ chỉ là một lần rung về sau của cùng chiếc chuông ấy, lần thứ tư.

Tìm nhịp ấy bằng cách nào? Muốn đúng lúc cho một em có cấp 4 thì phải rung ở một bội của 4, muốn đúng lúc cho một em có cấp 6 thì phải rung ở một bội của 6. Muốn đúng lúc cho tất cả thì phải là bội chung của mọi cấp, và nhịp đầu tiên như thế là **bội chung nhỏ nhất** của chúng. Mặt số nào cũng vậy.

## Có em nào phải đợi đến đúng lúc chuông rung không?

Ở mặt số 65, chuông rung đúng lúc em chậm nhất về nhà. Ta dễ nghĩ rằng lúc nào cũng thế, cứ đợi người chậm nhất rồi rung là xong. Nhưng hãy lấy hai vũ công thôi, trên sân nhỏ mười ba phiến. Vũ công số 3 cứ 3 nhịp lại ở nhà, vũ công số 5 cứ 4 nhịp lại ở nhà. Người chậm hơn về ở nhịp 4, nhưng lúc ấy người kia vừa ra khỏi cửa. Mãi đến nhịp 12 hai người mới gặp nhau ở nhà.

Nhưng khi mọi phần tử khả nghịch cùng nhảy thì có thêm những người khác. Đã có vũ công số 3 và số 5 thì cũng có cả tích của họ, và $3\cdot5=15$ là vũ công số 2. Người ấy cần bao nhiêu nhịp?

Vũ công số 2 ở nhà vào nhịp $k$ khi $3^k\cdot5^k\equiv1$. Giả sử đúng là như vậy. Khi đó, vào nhịp $4k$, vũ công số 2 cũng ở nhà. Lúc ấy vũ công số 5 cũng ở nhà, nên thừa số $5^{4k}$ bằng 1, bỏ đi được, và còn lại $3^{4k}\equiv1$. Vậy vũ công số 3 ở nhà vào nhịp $4k$, tức là 3 là ước của $4k$. Mà 3 và 4 không có ước chung nào ngoài 1, nên 3 là ước của $k$. Tương tự, ta xét nhịp $3k$. Lúc ấy vũ công số 3 ở nhà, vũ công số 5 cũng phải ở nhà, nên 4 là ước của $k$. Do đó $k$ là bội của 12. Tích của hai người có cấp 12, đúng bằng nhịp mà hai người gặp nhau.

![Hình 2. Vũ công số 3 cứ 3 nhịp lại ở nhà, vũ công số 5 cứ 4 nhịp. Tích của họ, vũ công số 2, chỉ ở nhà khi cả hai cùng ở nhà.](figs/02-vi.svg)

Muốn thế, hai cấp phải không có ước chung nào ngoài 1. Vũ công số 5 và số 8 đều cần 4 nhịp, mà $5\cdot8=40$ là vũ công số 1, người chẳng bao giờ ra khỏi nhà.

Nhưng trong tất cả các em, bao giờ cũng tìm được những em thích hợp. Hãy trở lại mặt số 65. Chuông rung ở nhịp 12, mà $12=4\cdot3$. Thừa số 4 phải đến từ cấp của một em nào đó, nếu không thì bội chung nhỏ nhất đã chẳng có nó. Em số 8 là một em như vậy, cấp của em là 4. Thừa số 3 cũng phải đến từ một em nào đó, chẳng hạn em số 4, có cấp 6. Số 6 thừa mất một thừa số 2. Vậy ta cho em số 4 bước hai bước liền một lúc. Số mới của em là $4\cdot4=16$, và em số 16 về nhà sau 3 bước nhảy như thế.

Bây giờ hai cấp là 4 và 3, không có ước chung nào ngoài 1, và $8\cdot16=128$ là em số 63. Vậy em số 63 có cấp 12. Chỉ mình em ấy thôi cũng đủ bắt chuông đợi đến nhịp 12.

Ở mặt số khác cũng làm như vậy. Ta tách nhịp chuông thành tích các lũy thừa của những số nguyên tố khác nhau. Với mỗi lũy thừa, có một em mà cấp chứa lũy thừa ấy. Nếu cấp của em lớn gấp $r$ lần mức cần thì cho em bước $r$ bước liền một lúc. Cuối cùng, ta nhân tất cả các em ấy lại. Vậy $\lambda_C(n)$ cũng là **cấp lớn nhất**.

## Ba mặt số nhỏ thay cho một mặt số lớn

Ghi cấp của bốn mươi tám em thì mất công lắm. Có cách đỡ hơn: đặt lên mỗi mặt số nhỏ một bàn chân, như trong câu chuyện về chiếc ổ khóa. 65 bằng 5 nhân 13, nên một em trên 65 phiến đá nhảy một chân trên mặt số 5 và một chân trên mặt số 13. Chân trái có chuông riêng ở nhịp 4, vì trên mặt số có $p$ phiến, $p$ nguyên tố, luôn có người cần đủ $p-1$ nhịp. Chân phải có chuông ở nhịp 12. Em ấy ở nhà khi cả hai chân ở nhà, nên chuông lớn rung vào lúc hai chuông nhỏ lần đầu cùng rung. Có ba mặt số nhỏ thì phải cần ba chân, nhưng quy tắc vẫn thế.

| Mặt số | Các phần | Chuông của từng phần | Chuông của mặt số | Phần tử khả nghịch |
|---:|---|---|---:|---:|
| 15 | 3 và 5 | 2, 4 | 4 | 8 |
| 65 | 5 và 13 | 4, 12 | 12 | 48 |
| 105 | 3, 5 và 7 | 2, 4, 6 | 12 | 48 |
| 100 | 4 và 25 | 2, 20 | 20 | 40 |
| 24 | 8 và 3 | 2, 2 | 2 | 8 |

![Hình 3. Mặt số 105 gồm ba mặt số nhỏ, chuông rung cứ sau 2, 4 và 6 nhịp. Ở nhịp 12, cả ba chuông lần đầu tiên cùng rung.](figs/03-vi.svg)

Còn chuông của từng phần thì tra ở hai ngọn tháp. Lũy thừa của một số nguyên tố lẻ có căn nguyên thủy, nên chuông rung ở nhịp $\varphi$. Mặt số 2 và 4 cũng có. Từ tầng 8 trở lên, tháp của số 2 đi trước một tầng, và chuông rung ở một nửa của $\varphi$. Sau đó chỉ còn việc tìm bội chung nhỏ nhất.

Dòng cuối của bảng làm bà bếp phiền lòng. Trên mặt số 24 phiến đá, chuông rung ngay ở nhịp 2, khi thìa còn chưa kịp bày. Ở đó có tám em, em nào cũng bước ra một bước rồi bước về một bước, tức là số nào cũng là nghịch đảo của chính nó: $5\cdot5=25$, $7\cdot7=49$ và $11\cdot11=121$ đều là 1.

## Vị khách có giấy tờ hợp lệ

Tối hôm trước, bà Lennadom đã mở tiệc mời các mặt số nguyên tố. Đến cửa thì phải trình giấy. Trên mặt số có $p$ phiến, $p$ nguyên tố, mọi phần tử khả nghịch đều ở nhà vào nhịp $p-1$. Vì thế, khách có $n$ phiến đá thì bà hỏi: vào nhịp $n-1$, các phần tử khả nghịch của anh có ở nhà cả không?

Số 15 bị từ chối ngay. Chuông của nó rung ở nhịp 4, 8, 12 và 16, trong đó không có 14. Vào nhịp 14, em số 2 đang đứng trên phiến 4.

Rồi đến số 561. Vào nhịp 560, cả 320 phần tử khả nghịch của nó đều ở nhà, không thiếu ai, và tờ giấy được đóng dấu. Chỉ có con mèo Euclid đi một vòng quanh vị khách rồi ngồi xuống ngay trước vạt áo choàng. Vì $561=3\cdot11\cdot17$. Ba chuông nhỏ rung ở nhịp 2, 10 và 16, chuông lớn rung ở nhịp $\lambda_C(561)=80$, và

$$560=7\cdot80.$$

![Hình 4. Tờ giấy của số 561. Chuông của nó rung ở nhịp 80, và lần rung thứ bảy rơi đúng vào nhịp 560.](figs/04-vi.svg)

Vậy tờ giấy nói đúng sự thật, nhưng nó không hề nói "nguyên tố". Số nguyên tố nào cũng qua được phép thử này, và 561 cũng qua được. Số $\varphi(561)=320$ không giải thích được chuyện ấy, bởi 320 không phải là ước của 560. Nhịp chuông thì giải thích được.

::: {.verse}
**Sáu cái chân**

| Khách khoe: "Tôi nguyên tố!"
| Giấy có dấu đàng hoàng.
| Áo choàng dài tận cổ,
| Mũ đội thật nghiêm trang.
|
| Mèo chui vào gấu áo,
| Đếm được sáu cái chân:
| Ba, Mười Một, Mười Bảy
| Cõng nhau giả một thân.
:::

## Ổ khóa mở sau hai lần chuông rung

Nhịp chuông còn có ích cho việc khóa thư. Chị của bà bếp muốn biết trong món súp có bao nhiêu hạt tiêu, mà không để ai khác đọc được câu trả lời. Bà chị lấy mặt số $33=3\cdot11$ phiến đá. Hai chuông nhỏ rung ở nhịp 2 và 10, nên chuông lớn rung ở nhịp 10. Bà cho mọi người biết mặt số ấy và số 3, còn số 7 thì bà giữ kín.

Câu trả lời là 4 hạt. Bà bếp cho vũ công số 4 nhảy ba nhịp và chỉ ghi lại chỗ người ấy dừng: $4^3=64$ là phiến 31. Bà chị lấy 31 làm vũ công, rồi cho nhảy bảy nhịp. Gộp lại là bảy lần ba nhịp của vũ công số 4, mà

$$21=10+10+1.$$

Đến nhịp 20, chuông đã rung hai lần và vũ công số 4 đang ở nhà. Thêm một nhịp nữa thì anh đứng đúng trên con số của mình. Bà chị đọc được số 4. Với phần tử khả nghịch nào khác cũng vậy, vì ở nhịp 20 thì tất cả đều ở nhà.

![Hình 5. Khóa mất ba nhịp, từ lúc khóa đến lúc mở xong là bảy lần ba nhịp. Sau hai lần chuông rung còn thừa một nhịp, và nhịp ấy cho thấy con số.](figs/05-vi.svg)

Ai cũng khóa được bằng số 3. Nhưng muốn mở thì cần số 7, mà số ấy tìm được nhờ nhịp chuông: $3\cdot7$ hơn một bội của 10 đúng 1 đơn vị. Ở những ổ khóa thật, $n$ là tích của hai số nguyên tố rất lớn $p$ và $q$. Chuông rung ở bội chung nhỏ nhất của $p-1$ và $q-1$, nên ai biết $p$ và $q$ thì tìm ra ngay nhịp ấy. Người chỉ có $n$ trong tay thì trước hết phải tách được $n$, mà với $n$ lớn, chưa ai tìm ra cách làm nhanh trên máy tính thông thường.

## Con đường đã đi

![Hình 6. Từ cấp của mọi em nhỏ đến một hồi chuông, và hồi chuông ấy dùng để làm gì.](figs/06-vi.svg)

Lần này chuông rung ở nhịp 12, và nồi súp mới còn nóng hổi. Sau đó còn phải trả tiền cho dàn nhạc: một đồng vàng chia cho bảy nhạc công. Giáo sư Abel xé một dải giấy từ cuộn giấy trong bếp và bắt đầu chia 1 cho 7. Được sáu chữ số thì ông dừng lại, nhìn phần còn dư, và phần dư lại là 1. Có vẻ như trên dải giấy vừa có ai về đến nhà. Ai vậy?

## Bí mật toán học

> **Hàm Carmichael.** Với $n\ge2$, gọi $\lambda_C(n)$ là số $e\ge1$ nhỏ nhất sao cho $a^e\equiv1\pmod n$ với **mọi** phần tử khả nghịch $a$. Đó là bội chung nhỏ nhất của cấp của tất cả các phần tử khả nghịch, nó là ước của $\varphi(n)$, và có một phần tử khả nghịch có cấp đúng bằng nó.
>
> **Cách tính.**
>
> $$\begin{gathered}\lambda_C(p^k)=p^{k-1}(p-1)\quad(p\text{ lẻ})\\\lambda_C(2)=1,\quad\lambda_C(4)=2,\quad\lambda_C(2^k)=2^{k-2}\ (k\ge3)\\\lambda_C(mn)=\operatorname{lcm}(\lambda_C(m),\lambda_C(n))\ \text{ nếu }\gcd(m,n)=1\end{gathered}$$
>
> **Tích của hai phần tử khả nghịch.** Nếu cấp của $a$ và cấp của $b$ nguyên tố cùng nhau thì cấp của $ab$ bằng tích của hai cấp ấy.

Ký hiệu lcm là bội chung nhỏ nhất, gcd là ước chung lớn nhất. Modulo $n$ có căn nguyên thủy khi và chỉ khi $\lambda_C(n)=\varphi(n)$. Một hợp số $n$ mà $\lambda_C(n)$ là ước của $n-1$ gọi là **số Carmichael**, và 561 là số nhỏ nhất trong số đó. Phần lớn sách viết là $\lambda(n)$, nhưng trong cuốn sách này có một hàm khác cũng mang chữ lambda.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\lambda_C(n)$ | Một hồi chuông cho cả bọn trẻ | Nhịp đầu tiên đúng với mọi người |
| Cấp nguyên tố cùng nhau thì nhân lại | Vũ công số 3 và số 5 thành vũ công số 2 | Luôn có một em phải đợi đến lúc chuông rung |
| Bội chung nhỏ nhất của các phần | Mỗi bàn chân một chiếc chuông nhỏ | Tìm nhịp chuông mà không cần nhảy |
| 561 | Ba số trong một chiếc áo choàng | Qua phép thử chưa phải là nguyên tố |
| Số mũ modulo $\lambda_C(n)$ | Hai lần chuông rung và một nhịp | Khóa và mở |

## Thử nghĩ xem

1. Trên mặt số có $1001=7\cdot11\cdot13$ phiến đá, chuông rung ở nhịp nào?
2. Trên sân mười ba phiến, vũ công số 12 cần 2 nhịp, vũ công số 3 cần 3 nhịp. Tích của họ là vũ công nào, và người ấy cần bao nhiêu nhịp?
3. Số 1105 là $5\cdot13\cdot17$. Nó có vào được bữa tiệc không?

::: {.answers}
**Lời giải.** 1. Các chuông nhỏ rung ở nhịp 6, 10 và 12, nên chuông lớn rung ở nhịp 60. Có 720 phần tử khả nghịch. 2. $12\cdot3=36$ là vũ công số 10, và người ấy cần $2\cdot3=6$ nhịp. 3. Các chuông nhỏ rung ở nhịp 4, 12 và 16, chuông lớn ở nhịp 48. Mà $1104=23\cdot48$. Vậy là được, nó vào với một tờ giấy hợp lệ dù không phải là số nguyên tố.
:::

## Ghi chú lịch sử

**Có bao nhiêu vị khách như thế?** Năm 1885, Václav Šimerka in một danh sách bảy vị khách như vậy: 561, 1105, 1729, 2465, 2821, 6601 và 8911. Hầu như không ai để ý. Năm 1910, nhà số học người Mỹ Robert Carmichael cũng tìm ra số 561. Người ta từng tin ông là người đầu tiên, nên những số ấy mang tên ông. Trong nhiều năm, không ai biết chúng có vô hạn hay danh sách sẽ dừng ở đâu đó. Đến năm 1994 câu hỏi mới có lời giải, nhờ W. R. Alford, A. Granville và C. Pomerance, và câu trả lời là: có vô số số Carmichael. Vậy với những số lớn, luật ở cửa của bà Lennadom vẫn không an toàn hơn chút nào.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Robert Daniel Carmichael", MacTutor History of Mathematics Archive; F. Lemmermeyer, "Václav Šimerka: quadratic forms and factorization", arXiv 1201.0282.*
